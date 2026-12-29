"""Entropy extrema versus equilibrium in the Phase 345 radial model."""
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from scipy.linalg import eigvalsh, cholesky, solve as linear
from phase345 import modes, ent, charged, solve, step, save, margin
from phase282core import assess

out=Path(__file__).resolve().parents[1]/'data'/'phase346'
out.mkdir(exist_ok=True)
grams=(4/3,2.)
grids=((100,40),(160,40),(172,80),(240,40))
peak,states,shape,changes,stable,scan=[],[],[],[],[],[]
roots=[]


class Flat:
    def __init__(self,base,shift=0.):
        self.base,self.shift=base,shift

    def sol(self,y):
        F,u=self.base.sol(y-self.shift)[:2]
        return np.array([F,u,0*F,0*F])


def optimise(f,lo=.25,hi=4.):
    res=minimize_scalar(lambda t:-f(np.exp(t)),bounds=(np.log(lo),np.log(hi)),
                        method='bounded',options={'xatol':2e-6})
    assert res.success
    return np.exp(res.x)


def state_test(w,V):
    # Scale the cross block of the real Gaussian precision at fixed Hamiltonian.
    W=(V*w)@V.T
    D=W.copy()
    D[::2,::2]=0
    D[1::2,1::2]=0
    def perturb(e):
        B=W+e*D
        C=linear(B,np.eye(len(w)),assume_a='pos')
        L=cholesky(C[::2,::2]/2,lower=True)
        nu=np.sqrt(eigvalsh(L.T@(B[::2,::2]/2)@L))
        t=nu[nu>.5+1e-10]-.5
        entropy=np.sum((1+t)*np.log1p(t)-t*np.log(t))/np.log(2)
        energy=np.sum((D@C)*D)*e*e/4
        return entropy,energy
    s0,_=perturb(0.)
    assert abs(s0-ent(w,V)[0])<1e-8
    for h in (.01,.005):
        sp,ep=perturb(h)
        sm,em=perturb(-h)
        assert sp>s0>sm and min(ep,em)>0
        yield [h,s0,sm,sp,(sp-sm)/(2*h),em,ep,(ep+em)/(2*h*h)]


def run_case(k,sol,n,R,flat):
    @lru_cache(None)
    def pair(b,m=1.,v=1.,shift=0.):
        s=Flat(flat,shift) if shift else sol
        data=[ent(*modes(s,k,b,g,n,R,m,v)) for g in grams]
        a,c=[3*r[0] for r in data]
        return np.array([a+c,a,c,min(r[1] for r in data)])

    def total(b): return pair(b)[0]
    b=optimise(total)
    gap_b=optimise(lambda x:-pair(x)[3])
    f=pair(b)
    h=.005
    left,right=pair(b*np.exp(-h)),pair(b*np.exp(h))
    deriv=(right-left)/(2*h)
    curv=(right[0]+left[0]-2*f[0])/h**2
    assert left[0]<f[0]>right[0] and curv<0 and .25<b<4
    peak.append([k,n,R,b,*f,curv,*deriv,gap_b,pair(gap_b)[3]])
    print('peak',k,n,R,b,f[0],deriv[1],gap_b,flush=True)
    if n==160:
        for x in np.geomspace(.25,4,25):
            scan.append([k,x,*pair(x)])
        assert f[0]>=max(r[2] for r in scan if r[0]==k)
        for g in grams:
            for row in state_test(*modes(sol,k,b,g,n,R)):
                states.append([k,b,g,*row])
        for m,v in [(1.,1.),(.8,1.),(1.25,1.),(1.,.8),(1.,1.25),(.8,1.25),(1.25,.8)]:
            x=optimise(lambda t:pair(t,m,v)[0])
            changes.append([k,m,v,x,x/b,pair(x,m,v)[0],m*x,v/x])
            if abs(m*v-1)<1e-10:
                np.testing.assert_allclose(pair(b*v,m,v),f,atol=1e-8)
                assert abs(x/b-v)<1e-4
        # The reference and dropped-square forms at b=1 in scaled coordinates.
        for g in (-1,0,2):
            val=margin(sol,k,1.,g,R,n,drop=(g==2))
            stable.append([k,n,R,g,val])
            assert val>0
    if not k:
        for h in (.01,.005):
            def slope(x):
                return (pair(x,shift=h)[0]-pair(x,shift=-h)[0])/(2*h)
            root=brentq(slope,1.,b,xtol=2e-6)
            second=(pair(root,shift=h)[0]+pair(root,shift=-h)[0]-2*total(root))/h**2
            roots.append([n,R,h,root,total(root),slope(root),second])
            print('shape root',root,second,flush=True)
            for x in (1.,b):
                sp=pair(x,shift=h)[0]
                sm=pair(x,shift=-h)[0]
                shape.append([n,R,x,h,sm,total(x),sp,(sp-sm)/(2*h)])


def run():
    base=solve(1.,2e-5,150.,1e-7)
    a,_=assess(base,1.,2e-5,150.)
    print('virial',a['virial'],flush=True)
    save(out,'virial','gradient coulomb relative_error',[[a['gradient'],a['coulomb'],a['virial']]])
    for k in (0.,.05,.10):
        if k:
            base=step(1.,k,2e-5,150.,1e-7,base)
            sol,_=charged(k,1.,lambda y:base.sol(y)[[0,1,4,5]])
        else:
            sol=Flat(base)
        for n,R in grids:
            run_case(k,sol,n,R,base)
    save(out,'peak','k cells outer b bits sector4over3 sector2 gap curvature slope slope4over3 slope2 gap_slope gap_b min_gap',peak)
    save(out,'scan','k b bits sector4over3 sector2 gap',scan)
    save(out,'states','k b gram step bits minus plus slope energy_minus energy_plus quadratic',states)
    save(out,'shape','cells outer b step minus bits plus slope',shape)
    save(out,'changes','k pole vertex b ratio bits pole_b vertex_over_b',changes)
    save(out,'stability','k cells outer gram lower_margin',stable)
    save(out,'roots','cells outer step b bits slope curvature',roots)


if __name__=='__main__':
    run()
