"""Finite frame dragging with an inferred source. G=c=M=core scale=1."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase318'
pi = np.pi
spins = [0.,.25,-.25,.4,-.4,1.]
def ode(u,y):
    f = 1-2*u*(1-u*u)
    return [-y[0]/f,6*u*u*y[0]/np.sqrt(f)]

bg = solve_ivp(ode,[0,1],[1,0],method='DOP853',rtol=2e-13,atol=1e-15,dense_output=True)
assert bg.success


def metric(r,j):
    u = 1/np.sqrt(1+r*r)
    f = 1-2*u*(1-u*u)
    n,w = bg.sol(u)
    return f,n,j*w


def stress(r,s,j):
    # 8 pi times the normal-frame stress. Return positive momentum density.
    f,n,w = metric(r,j)
    u = 1/np.sqrt(1+r*r)
    d = 6*u**5
    a = (1-f)/(4*f)
    h = 9*j*j*r**4*u**10*s*s
    p = 15*j*r*s*u**7*np.sqrt(f)
    return d-h,h,d*a-h,d*a-3*h,p


def coordinate(x,j):
    r,t = x[1:3]
    f,n,w = metric(r,j)
    b = (r*np.sin(t))**2
    g = np.diag([-n*n+b*w*w,1/f,r*r,b])
    g[0,3] = g[3,0] = -b*w
    return g


def diff(fun,x):
    def deriv(e):
        h = .0005
        return sum(c*fun(x+k*h*e) for c,k in [(1,-2),(-8,-1),(8,1),(-1,2)])/(12*h)
    return np.array([deriv(e) for e in np.eye(4)])


def check(r,t,j):
    # Independent Ricci calculation from coordinate metric derivatives.
    def g(x):
        return coordinate(x,j)
    def connection(x):
        a = diff(g,x)
        return .5*np.einsum('kl,ijl->kij',np.linalg.inv(g(x)),a+a.swapaxes(0,1)-a.transpose(1,2,0))
    x = np.array([0,r,t,0])
    c = connection(x)
    dc = diff(connection,x)
    R = (np.einsum('kkij->ij',dc)-np.einsum('jkik->ij',dc)
         +np.einsum('kkl,lij->ij',c,c)-np.einsum('kjl,lik->ij',c,c))
    G = R-.5*g(x)*np.trace(np.linalg.solve(g(x),R))
    f,n,w = metric(r,j)
    E = np.diag([1/n,np.sqrt(f),1/r,1/(r*np.sin(t))])
    E[0,3] = w/n
    a,b,d,e,p = stress(r,np.sin(t),j)
    ref = np.diag([a,b,d,e])
    ref[0,3] = ref[3,0] = -p
    return abs(E@G@E.T-ref).max()


def zeroes(fun):
    r = np.geomspace(.01,100,1500)
    y = fun(r)
    return [brentq(fun,r[i],r[i+1]) for i in np.flatnonzero(y[:-1]*y[1:]<0)]


def speed(r,j):
    f,n,w = metric(r,j)
    return r*w/n


def slope(r,j):
    f,n,w = metric(r,j)
    return (1-f)/(2*f)-1-6*j*r**3/(np.sqrt(f)*(1+r*r)**2.5)


def audit():
    rows,clocks,rings,tests = [],[],[],[]
    r = np.geomspace(1e-5,1e5,10001)
    peak = minimize_scalar(lambda x:-speed(x,1),bounds=(0,8),method='bounded')
    print('peak',peak.x,-1/peak.fun)
    for j in spins:
        for x,t in [(.5,.8),(1.4,pi/2),(3.,1.1)]:
            err = check(x,t,j)
            tests.append([j,x,t,err])
            assert err<2e-6,err
        margins = []
        for s in np.linspace(0,1,65):
            a,b,c,d,p = stress(r,s,j)
            root = np.sqrt(np.maximum(0,(a+d)**2-4*p*p))
            energy = (a-d+root)/2
            norm = 6/(1+r*r)**2.5
            margins.append([np.min(v/norm) for v in (a+d-2*abs(p),a-d,energy-abs(b),energy-abs(c))])
        margins = np.min(margins,axis=0)
        assert (min(margins)>0)==(abs(j)<1)
        def integrals(u):
            # du measure, integrated angles. m'=3 r^2 u^5, Jenc=j (r u)^5.
            n,w = bg.sol(u)
            w *= j
            z = np.sqrt(1-u*u)
            f = 1-2*u*z*z
            # |dr/du|=1/(u^2 z)
            mass = 3*z*u
            ang = 5*j*z**3*u
            loss = 3*j*j*z**5*u*u
            return np.array([mass-loss,loss,ang,n/np.sqrt(f)*mass*(1+(1-f)/(2*f)),
                             -4*loss*n/np.sqrt(f),2*w*ang])
        v = [quad(lambda u:integrals(u)[i],0,1,epsabs=1e-11,epsrel=1e-11)[0] for i in range(6)]
        np.testing.assert_allclose([sum(v[:2]),v[2],sum(v[3:])],[1,j,1],atol=1e-10,rtol=0)
        erg = zeroes(lambda r:abs(speed(r,j))-1)
        rows.append([j,*v,*margins,-abs(j)*peak.fun,*((erg+[0,0])[:2])])
        for x in [0.,.5,1.,2.,4.,100.]:
            f,n,w = metric(x,j)
            v0 = speed(x,j)
            if abs(v0)<1:
                rate = n*np.sqrt(1-v0*v0)
                plus,minus = 2*pi*x/(n+x*w),2*pi*x/(n-x*w)
                np.testing.assert_allclose(plus-minus,-4*pi*x*x*w/rate**2,atol=1e-10)
            else:
                rate = plus = minus = np.nan
            clocks.append([j,x,n,w,v0,rate,plus,minus,(plus-minus)*rate])
        for sign in (-1,1):
            for x in zeroes(lambda r:slope(r,sign*j)):
                f,n,w = metric(x,j)
                h = n/x+sign*w
                rings.append([j,sign,x,h,2*pi/abs(h),'stable' if slope(x+1e-5,sign*j)>0 else 'unstable'])
    save(out,'budget','J matter_mass geometric_mass volume_J static_Komar correction_Komar shift_Komar null_margin azimuth_margin radial_margin polar_margin peak_speed ergo_inner ergo_outer',rows)
    save(out,'clocks','J r lapse omega speed fixed_rate plus minus proper_difference',clocks)
    save(out,'rings','J direction r signed_frequency period radial',rings)
    save(out,'einstein','J r theta absolute_error',tests)
    print('largest Einstein residual',max(row[-1] for row in tests))


def barrier(j,m,k,R):
    # Massless scalar, outgoing impedance at R, local flux basis at the well.
    l = abs(m)
    def radial(r):
        f,n,w = metric(r,j)
        B = n*np.sqrt(f)
        df = 2*r*(r*r-2)/(1+r*r)**2.5
        V = n*n*(l*(l+1)/r**2+((1-f)/r+df)/(2*r))
        return B,(k-m*w)**2-V
    turns = zeroes(lambda r:radial(r)[1])
    assert len(turns)==3
    x = zeroes(lambda r:slope(r,np.sign(m)*j))[0]
    assert turns[0]<x<turns[1]
    def rhs(r,y):
        B,p2 = radial(r)
        return [y[1]/B,-p2*y[0]/B]
    p = np.sqrt(radial(R)[1])
    q = np.sqrt(radial(x)[1])
    sol = solve_ivp(rhs,[R,x],[1+0j,1j*p],method='DOP853',rtol=2e-10,atol=1e-12)
    assert sol.success
    u,v = sol.y[:,-1]
    a,b = (u+v/(1j*q))/2,(u-v/(1j*q))/2
    transmission = p/(q*abs(a)**2)
    reflection = abs(b/a)**2
    error = abs(transmission+reflection-1)
    assert error<1e-7 and 0<transmission<1
    return [j,l,m,k,R,x,*turns,transmission,reflection,error]


def waves(pilot=False):
    rows = []
    for j in (0.,.25,-.25):
        for l in (4,8,12):
            m = l if j<0 else -l
            k = ((.2 if j==0 else .145) if pilot else .18)*l
            for R in (60,120):
                rows.append(barrier(j,m,k,R))
            print(j,l,rows[-1][-3],rows[-2][-3]/rows[-1][-3]-1)
            assert abs(rows[-2][-3]/rows[-1][-3]-1)<.01
    np.testing.assert_allclose(np.array(rows[6:12])[:,5:11],np.array(rows[12:])[:,5:11])
    save(out,'pilot' if pilot else 'waves','J ell m frequency outer match inner barrier_start barrier_end transmitted reflected balance',rows)


def scales():
    # CODATA 2022 and the Phase 317 length calibration
    me,mp,lp = 9.1093837139e-31,2.176434e-8,1.616255e-35
    rows = []
    for name,mass in [('reference',1.),('electron',me/mp),('core317',6.6274748272416235e-15/lp),
                      ('half_spin',np.sqrt(.5/.25))]:
        rows.append([name,mass,mass*mp/me,mass*lp,.25*mass**2,.5/mass**2])
    save(out,'scales','case mass_planck electron_masses core_metres J_over_hbar j_for_half_spin',rows)


def figure():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    r = np.linspace(.001,5,1200)
    colors = ['#414e61','#00786a','#b54a21']
    for j,c in zip([0.,.25,.4],colors):
        f,n,w = metric(r,j)
        a.plot(r,speed(r,j),label=f'j = {j:g}',color=c,lw=2)
        b.plot(r,n/r-w,color=c,lw=2,label=f'j = {j:g}')
        for i,x in enumerate(zeroes(lambda r:slope(r,-j))):
            _,n0,w0=metric(x,j)
            b.plot(x,n0/x-w0,'o',color=c,mfc='white' if i else c)
    a.axhline(1,color='#444444',ls='--',lw=1)
    a.set(xlim=(0,5),ylim=(-.05,1.42),xlabel='Radius / core scale',ylabel='Equatorial dragging speed / c',
          title='Fixed observers require speed below 1')
    a.legend()
    b.axhline(0,color='#444444',ls='--',lw=1)
    b.set(xlim=(0,5),ylim=(-.065,.32),xlabel='Radius / core scale',ylabel='Signed counter-rotating frequency',
          title='Inner stable and outer unstable light rings')
    b.legend(loc='lower right')
    fig.savefig(out/'twist.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(exist_ok=True)
    audit()
    scales()
    waves()
    waves(pilot=True)
    figure()
