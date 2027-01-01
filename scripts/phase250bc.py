"""Positive-frequency half-line model and angular synthesis."""
import numpy as np
import csv
from scipy.special import roots_legendre,beta
from phase250a import b,norm2,out,supported,times

pi=np.pi


def D(a,u,f):
    r=np.exp(-2*pi*u)
    return lambda k: np.sqrt(r)*np.exp(1j*a*(1-r)*k)*f(r*k)


def packets():
    k=np.geomspace(1e-5,300,12001)
    def norm(f): return np.sqrt(np.sum(abs(f)**2*k))
    with (out/'translations.csv').open('w',newline='') as stream:
        wr=csv.writer(stream,lineterminator='\n')
        wr.writerow('shape origin offset step relative_error composition_error mean_k'.split())
        for m in (1,2,4):
            def f(k): return k**m*np.exp(-(1+.3j*m)*k)
            mean=norm(np.sqrt(k)*f(k))**2/norm(f(k))**2
            np.testing.assert_allclose(mean,m+.5,atol=1e-12,rtol=0)
            for a in (-1.,0.,2.):
                for delta in (.25,1.,3.):
                    for h in (1e-4,1e-5,1e-6):
                        def K(c): return 1j*(D(c,h,f)(k)-D(c,-h,f)(k))/(2*h)
                        trial=(K(a)-K(a+delta))/(2*pi*delta)
                        err=norm(trial-k*f(k))/norm(k*f(k))
                        comp=0
                        for u in (-.1,.15):
                            shift=delta*(1-np.exp(-2*pi*u))
                            actual=D(a+delta,u,D(a,-u,f))(k)
                            comp=max(comp,norm(actual-np.exp(1j*k*shift)*f(k))/norm(f(k)))
                        assert comp<1e-12 and (h>1e-6 or err<1e-7)
                        wr.writerow([m,a,delta,h,err,comp,mean])


# Plane integral g(z) of f. Differentiate the second factor of its
# autocorrelation before integrating. Boundary terms vanish through order 3.
g=np.polynomial.Polynomial([1.,0.,-1/b**2])**6*(pi*b*b/(6*np.sqrt(norm2)))
der=[g.deriv(i) for i in range(4)]
x,w=roots_legendre(20)


def J(z,i):
    lo=np.maximum(-b,-b-z)
    hi=np.minimum(b,b-z)
    half=(hi-lo)/2
    y=(hi+lo)[:,None]/2+half[:,None]*x
    return half*((g(y)*der[i](y+z[:,None]))@w)


def angular(d,t,lam,N):
    # z=t-d mu, average directions about separation axis.
    u,v=roots_legendre(N)
    low=max(-1.,t-d)
    high=min(1.,t+d)
    edges=sorted(set([low,high,np.clip(0.,low,high)]))
    result=np.zeros(3)
    for l,r in zip(edges,edges[1:]):
        z=(r+l+(r-l)*u)/2
        mu=(t-z)/d
        weights=v*(r-l)/2*(1+lam*(3*mu**2-1)/2)
        for i in (1,2,3): result[i-1]-=weights@J(z,i)/(4*pi*d)
    return result


def synthesis():
    mass2=(2*pi*b**3*beta(1.5,6))**2/norm2
    with (out/'directions.csv').open('w',newline='') as stream:
        wr=csv.writer(stream,lineterminator='\n')
        wr.writerow('d t lambda order commutator q p match_error'.split())
        for d in (8,32,64,128):
            for t in times(d):
                for lam in (0.,.5,-.5):
                    for N in (14,28):
                        res=angular(d,t,lam,N)
                        if lam==0:
                            goal=supported(d,t)
                            err=max(abs(res[1:]-goal))
                        elif t<=d-1:
                            goal=-3*lam*mass2/(4*pi*d**3)*np.array([t,1.,0.])
                            err=max(abs(res-goal))
                        else: err=np.nan
                        if np.isfinite(err): assert err<1e-11
                        wr.writerow([d,t,lam,N,*res,err])
    # Check the abelian translation representation and its future cone.
    rng=np.random.default_rng(250)
    n=rng.normal(size=(200,3))
    n/=np.linalg.norm(n,axis=1)[:,None]
    k=rng.uniform(.1,8,len(n))
    def U(y): return np.exp(1j*k*(y[0]-n@y[1:]))
    for a,c in rng.normal(size=(20,2,4)):
        np.testing.assert_allclose(U(a)*U(c),U(a+c),atol=1e-13,rtol=0)
        r=np.linalg.norm(a[1:])
        assert np.min(a[0]-n@a[1:])>=a[0]-r-1e-13
        np.testing.assert_allclose(a[0]-(a[1:]/r)@a[1:],a[0]-r,atol=1e-13)


if __name__=='__main__':
    packets()
    synthesis()
