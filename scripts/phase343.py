"""Two identical Phase 340 visible packets. Joint correlations are controls."""
from pathlib import Path
import numpy as np
from scipy.linalg import eig_banded, expm
from scipy.optimize import brentq
from phase340 import neutral, matrices, packets, save

out = Path(__file__).resolve().parents[1]/'data'/'phase343'
out.mkdir(exist_ok=True)
U = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
sign = np.array([1.,-1.])


def local(sol,k,R,n):
    y,N,V,band = matrices(sol,k,R,n)
    lam,E = eig_banded(band,lower=True)
    assert min(lam)>0
    w = np.sqrt(lam)
    a = packets(y,V,.4,.25)[:,0]
    L = np.sqrt(np.repeat(N,3))
    q,p = E.T@(a*L),E.T@(a/L)
    assert abs(q@p-1)<1e-10
    return .5*np.sum(q*q/w),.5*np.sum(p*p*w)


def entropy(z):
    return (z+.5)*np.log(z+.5)-(z-.5)*np.log(z-.5)


def pair(nu,c,d):
    # Local canonical squeeze gives both marginal variances nu.
    x,p = nu*(1+sign*c),nu*(1+sign*d)
    v = np.sqrt(x*p)
    assert min(v)>.5
    gap = 2*np.arctanh(.5/v)
    def mix(a):
        return (U*a)@U.T
    X,P = mix(x),mix(p)
    Z = np.zeros((2,2))
    cov = np.block([[X,Z],[Z,P]])
    gen = np.block([[Z,mix(gap*x/v)],[-mix(gap*p/v),Z]])
    np.testing.assert_allclose(gen@cov+cov@gen.T,0,atol=1e-12)
    def auto(s):
        return (x@np.cos(gap*s))/(2*nu)
    # Strictly decreasing through this bracket since all phases are in (0,pi).
    end = np.pi/max(gap)
    assert auto(end)<0
    t = brentq(auto,0,end)
    cross = (sign*x)@np.cos(gap*t)/(2*nu)
    for scale in (.37,1.,2.8):
        event = brentq(lambda s:auto(s*scale),0,end/scale)
        flow = expm(gen*scale*event)
        np.testing.assert_allclose(flow@cov@flow.T,cov,atol=1e-11)
        np.testing.assert_allclose((flow@cov)[:2,:2]/nu,[[0,cross],[cross,0]],atol=1e-11)
        assert abs(event*scale-t)<1e-10
    info = 2*entropy(nu)-sum(entropy(v))
    assert info>=-1e-12
    if c==d==0:
        assert abs(cross)<1e-12 and abs(info)<1e-12
    return [*v,*gap,info,t,cross],gen


def pointers(gen):
    # Two equal circular amplitudes in quadrature. Passive c=d case only.
    data = []
    for side in (0,1):
        m = np.zeros(4)
        m[side],m[3-side] = 1.,1.
        def signal(s):
            return expm(gen*s)@m
        t = brentq(lambda s:signal(s)[side],0,np.pi/(2*gen[0,2])*1.1)
        z = signal(t)
        assert min(signal(s)[side] for s in np.linspace(0,t,101)[:-1])>0
        assert abs(z@z-2)<1e-10
        b = 1-side
        data.append([t,z[b],z[b]**2+z[b+2]**2-1])
    np.testing.assert_allclose(*data,atol=1e-12)
    return data[0]


def pure_check(nu):
    # Positive Schmidt amplitudes in the matched local number basis.
    r = (nu-.5)/(nu+.5)
    m = np.arange(32)
    a = np.sqrt((1-r)*r**m)
    assert abs(a@a-1)<1e-13
    c = (m[1:]@(a[1:]*a[:-1]))/nu
    assert abs(c-np.sqrt(1-.25/nu**2))<1e-13
    # Canonical phase POVM on A, read the conditional mean of B.
    theta = .73
    b = a*np.exp(-1j*m*theta)
    amp = b[:-1].conj()@(np.sqrt(m[1:])*b[1:])
    assert abs(np.angle(amp)+theta)<1e-12
    return [r,c,abs(amp),np.angle(amp),r**32]


def run():
    archive = np.genfromtxt(out.parent/'phase340'/'response.csv',names=True,
                            delimiter=',',dtype=None,encoding='utf8')
    base,tests,marks,pure = [],[],[],[]
    for k,sol in neutral(5e-5,80,5e-8):
        for R,n in [(40,300),(40,600),(80,646)]:
            x,p = local(sol,k,R,n)
            nu = np.sqrt(x*p)
            pure.append([k,R,n,*pure_check(nu)])
            row = archive[(archive['gravity']==k)&(archive['cells']==n)&
                (archive['radius']==.4)&(archive['width']==.25)&
                (archive['probe']=='visible')&(archive['off']==0)]
            assert len(row)==1 and abs(row['nu'][0]-nu)<1e-8
            base.append([k,R,n,row['lapse'][0],x,p,nu,2*np.arctanh(.5/nu),np.sqrt(1-.25/nu**2)])
            for c,d in [(0.,0.),(.05,.05),(.1,-.1),(.1,0.),(.1,.1)]:
                result,gen = pair(nu,c,d)
                tests.append([k,R,n,c,d,1-c*c,*result])
                if c==d:
                    marks.append([k,R,n,c,*pointers(gen)])
            assert abs(tests[-3][-1])<1e-12 and tests[-1][-1]>.1
    save(out,'pure','gravity outer cells ratio c conditional_amplitude partner_phase omitted_weight',pure)
    save(out,'local','gravity outer cells lapse X P nu gap pure_c',base)
    save(out,'pair','gravity outer cells c d conditional_fraction nu_plus nu_minus gap_plus gap_minus mutual_information event cross',tests)
    save(out,'pointers','gravity outer cells c event partner_Q partner_change',marks)
    for rows in (base,tests,marks):
        for row in rows:
            if row[2]==646:
                print(' '.join(f'{v:.8g}' for v in row))


if __name__=='__main__':
    run()
