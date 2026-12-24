"""Free rotation closure and independent charge Hessian checks."""
from pathlib import Path
import sys
import numpy as np
from phase201 import Box, harmonic, sn, mu, wt, rotation, low, direct, cuts, profile, base


def vacuum():
    rows = []
    for k in (1,3):
        # Orbital k receives the high branch at j=k-1 and low at j=k+1.
        high = np.array([1.,0.]) if k==1 else low(k-1)[::-1]*[1,-1]
        alpha = rotation(k-1,k)@high
        beta = rotation(k+1,k)@low(k+1)
        # Evaluate direct rotation norms independently of the overlaps.
        norms = []
        for j,(u,v) in [(k-1,high),(k+1,low(k+1))]:
            A,B = harmonic(j)
            norms.append(wt@((sn*A*u+mu*B*v)**2))
        directI = (1+sum(norms))/2
        pairI = alpha**2+beta**2
        assert abs(directI-pairI)<1e-12 and abs(pairI-1)<1e-12
        assert abs(rotation(k+1,k+2)@low(k+1))<1e-12
        rows.append([k,alpha,beta,directI,pairI,directI-pairI])
    return rows


def check(o,j):
    x,S,C = o.x,o.S,o.C
    a = x*np.exp(-x*x)
    b = -.7*x*np.exp(-2*x*x)
    modes = np.ones(1),a[:,None],b[:,None]
    expected = direct(o,j,modes)[-1,1]*2*np.exp(2/cuts[-1]**2)
    A,B = harmonic(j)
    # Polar tangent, represented by a Cartesian geodesic on S^3.
    # At fixed azimuth the volume measure is dU0 dU3 dphi.
    def integrand(e):
        from numpy.polynomial.legendre import Legendre
        P = Legendre.basis(j)*np.sqrt(2*(2*j+1)/3)
        def chart(z):
            s = np.sqrt(1-z*z)
            p = np.outer(a,P(z))
            q = np.outer(b,-s*P.deriv()(z)/np.sqrt(j*(j+1)))
            norm = np.sqrt(p*p+q*q)
            c,d = np.cos(e*norm), e*np.sinc(e*norm/np.pi)
            return c*C[:,None]-d*S[:,None]*p, c*S[:,None]*z+d*(C[:,None]*z*p-s*q)
        u,v = chart(mu)
        du,dv = chart(mu+1e-12j)
        det = (np.gradient(u,o.h,axis=0)*dv.imag-np.gradient(v,o.h,axis=0)*du.imag)/1e-12
        return 2*o.h/np.pi*((x*x)@det)@(wt*sn**2)
    h = .002
    measured = (integrand(h)+integrand(-h)-2*integrand(0))/(2*h*h)
    assert abs(expected-measured)<3e-5,(expected,measured)
    return [j,expected,measured,abs(expected-measured)]


def run(out):
    base.save(out,'vacuum','orbital first second direct pair residual',vacuum())
    o = Box(profile(),6,.005)
    base.save(out,'charge','j predicted measured error',[check(o,j) for j in (2,4)])
    data = np.genfromtxt(out/'response.csv',names=True,delimiter=',')
    def get(r,h,k,c):
        mask = (data['radius']==r)&(data['h']==h)&(data['max_orbital']==k)&(data['cutoff']==c)
        return data['correction'][mask].item()
    rows = []
    for c in cuts:
        value = get(32,.025,3,c)
        mesh = abs(get(32,.05,3,c)/value-1)
        angular = abs(get(32,.025,1,c)/value-1)
        size = abs(get(32,.05,3,c)/get(64,.05,3,c)-1)
        rows.append([c,value,mesh,angular,size,int(max(mesh,angular,size)<.01)])
    base.save(out,'stability','cutoff correction mesh angular radius pass_all',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
