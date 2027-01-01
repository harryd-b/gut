"""Signed pair costs on open cubic grids and their infinite volume limit."""
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
from functools import lru_cache
from phase255abe import save,graph

pi=np.pi


@lru_cache(None)
def kernel(offset):
    # Inverse of incidence times its transpose, via its heat semigroup.
    # t=(u/(1-u))^2 removes the large-time square root endpoint.
    def integrand(u):
        t=(u/(1-u))**2
        return np.prod(ive(offset,2*t))*2*u/(1-u)**3
    val,err=quad(integrand,0,1,epsabs=2e-13,epsrel=2e-12,limit=200)
    assert err<1e-11 and val>0
    return val


def pair():
    self_kernel=kernel((0,0,0))
    assert abs(6*(self_kernel-kernel((1,0,0)))-1)<1e-11
    for axis in ((1,0,0),(1,1,0),(1,1,1)):
        label=''.join(map(str,axis))
        unit=np.linalg.norm(axis)
        for m in (2,4,8,16,32,64):
            d=m*unit
            def G(i): return kernel(tuple(i*j for j in axis))
            # One-step radial differences about the same continuum midpoint.
            # Odd separations use translated half-integer lattice origins.
            slope=(G(m-1)-G(m+1))/(2*unit)
            assert slope>0
            for var in (.25,.5,1.,2.):
                for sign in (-1,1):
                    single=self_kernel/(2*var)
                    both=(self_kernel+sign*G(m))/var
                    cross=both-single-single
                    assert abs(cross-sign*G(m)/var)<1e-14
                    yield label,m,d,var,sign,single,both,cross,sign*slope/var,4*pi*var*d*abs(cross),4*pi*d*d*slope


def finite():
    for L in (9,17,33,65,129,257):
        # Sum Dirichlet sine modes. Open boundary faces couple to ground.
        k=np.arange(1,L+1)*pi/(L+1)
        lam=2-2*np.cos(k)
        center=(L+1)//2
        cases=[(axis,m) for axis in ((1,0,0),(1,1,0),(1,1,1))
               for m in (2,4,8,16,32,64) if 2*m<=L]
        configs=[]
        for axis,m in cases:
            delta=np.array(axis)*m//2
            A=np.sin((center-delta)[:,None]*k)*np.sqrt(2/(L+1))
            B=np.sin((center+delta)[:,None]*k)*np.sqrt(2/(L+1))
            configs.extend([A*A,B*B,A*B])
        X,Y,Z=np.array(configs).transpose(1,0,2)
        denom=lam[:,None]+lam[None,:]
        sums=np.zeros(len(X))
        for i,l in enumerate(lam):
            sums+=X[:,i]*np.sum((Y@(1/(denom+l)))*Z,axis=1)
        if L==9:
            D,_,_=graph(L)
            from scipy.sparse.linalg import splu
            solver=splu((D@D.T).tocsc())
        for (axis,m),(aa,bb,ab) in zip(cases,sums.reshape(-1,3)):
            offset=tuple(m*j for j in axis)
            ref=kernel(offset)
            assert 0<ab<ref and abs(aa-bb)<1e-12
            if L==9:
                delta=np.array(offset)//2
                idx=[np.ravel_multi_index(tuple(center-1+sign*delta),(L,)*3) for sign in (-1,1)]
                values=[]
                for u,v in ((1,0),(0,1),(1,1),(1,-1)):
                    q=np.zeros(L**3)
                    q[idx]=[u,v]
                    F=D.T@solver.solve(q)
                    values.append(F@F/2)
                np.testing.assert_allclose(values,[aa/2,bb/2,(aa+bb)/2+ab,(aa+bb)/2-ab],rtol=0,atol=1e-12)
            for sign in (-1,1):
                both=(aa+bb)/2+sign*ab
                cross=both-aa/2-bb/2
                yield L,''.join(map(str,axis)),m,sign,aa/2,bb/2,both,cross,sign*ref,ab/ref,sign/(6*L*L)


if __name__=='__main__':
    rows=list(pair())
    save('pairs','axis steps d variance sign single both cross outward scaled_cost scaled_slope',rows)
    fits=[]
    for ax in ('100','110','111'):
        sub=np.array([r[1:] for r in rows if r[0]==ax and r[1]>=8 and r[3]==1 and r[4]==1])
        powers=[np.polyfit(np.log(sub[:,1]),np.log(sub[:,j]),1)[0] for j in (6,7)]
        assert abs(powers[0]+1)<.05 and abs(powers[1]+2)<.05
        fits.append([ax,*powers])
    save('powers','axis cross_power slope_power',fits)
    boxes=list(finite())
    for ax in ('100','110','111'):
        for L in sorted(set(r[0] for r in boxes)):
            vals=[r[7] for r in boxes if r[0]==L and r[1]==ax and r[3]==1]
            assert np.all(np.diff(vals)<0)
    save('boxes','size axis steps sign self_A self_B both cross infinite fraction outer_only',boxes)

    fixed=[]
    for ax in ((1,0,0),(1,1,0),(1,1,1)):
        unit=np.linalg.norm(ax)
        code=''.join(map(str,ax))
        slopes=[]
        for m in (8,16,32,64):
            lo=kernel(tuple((m-2)*i for i in ax))
            hi=kernel(tuple((m+2)*i for i in ax))
            slope=(lo-hi)/(4*unit)
            assert slope>0
            slopes.append(slope)
            for sign in (-1,1):
                fixed.append([code,m,m*unit,sign,sign*lo,sign*hi,sign*slope,0.])
        power=np.polyfit(np.log(np.array([8,16,32,64])*unit),np.log(slopes),1)[0]
        assert abs(power+2)<.05
        print(code,'fixed midpoint power',power)
    save('fixed','axis steps d sign closer farther outward exterior_only_outward',fixed)
