"""Translation-coordinate action and spectral controls for the winding pair."""
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from phase161 import save
from phase207 import core,jac,rule,eye
from phase207_tail import mul

OUT=Path(__file__).resolve().parents[1]/'data'/'phase236'
pi=np.pi


def potential(n):
    r,w=rule(n)
    r,w=.75*r,.75*w
    mu,v=rule(n)
    mu=2*mu-1
    direction=np.column_stack([np.sqrt(1-mu**2),0*mu,mu])
    p=(r[:,None,None]*direction[None,:,:]).reshape(-1,3)
    weights=4*pi*np.outer(r*r*w,v).ravel()
    def left(x):
        conjugate=core(x,eye)*[1,-1,-1,-1]
        return mul(conjugate[:,None,:],jac(x,eye,.01/n).transpose(0,2,1))
    base=left(p)
    inertia=weights@np.sum(base**2,axis=2)
    # A meridian alone integrates rotational scalars, not x/y separately.
    assert abs(inertia[:2].mean()-inertia[2])<1e-5
    double=inertia.sum()
    for d in (0.,.05,.1,.25,.5,.75,1.,1.25,1.5,2.,3.):
        # C1^-1 d(C1 C2^-1) C2 = C1^-1 dC1 - C2^-1 dC2
        cross=weights@np.sum(base*left(p-[0,0,d]),axis=(1,2))
        cost=double-cross
        if d==0:
            assert abs(cost)<1e-11
        else:
            assert cost>0
        if d>=1.5:
            assert abs(cost-double)<1e-12
        yield [n,d, double/2,double/3,cost]


def tests():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[row for n in (48,96,144) for row in potential(n)]
    error=max(abs(a[-1]-b[-1]) for a,b in zip(rows[-11:],rows[-22:-11]))
    print('max potential difference',error,rows[-1])
    assert error<1e-4
    save(OUT,'action','order separation isolated_energy inertia pair_energy',rows)
    # Conditional independent histories, isotropic in four dimensions.
    response=[]
    for nu in (.5,1.,2.):
        for R in (2.,3.):
            area=pi*R**2
            for phase in (.1,.01,.001):
                B=phase/area
                finite=2*nu*(2*np.sin(B*area/2)**2)/(6*B*B)
                exact=nu*area**2/6
                assert abs(finite/exact-1)<phase**2/10
                response.append([nu,R,B,finite,exact])
    save(OUT,'variance','trial_density radius field secant predicted',response)
    # Spectral kernels: one illustrative massive scalar pair, mass=1;
    # neutral three-wave cut normalized to rho=s^3 through s=1.
    spectral=[]
    for q in (1.,.1,.01,.001,.0001,.00001):
        # s=4/(1-v^2); v is the speed of either member
        pair=quad(lambda v:2*v**4*q/(4+q*(1-v*v)),0,1)[0]/(48*pi**2)
        neutral=quad(lambda s:q*s*s/(s+q),0,1,epsabs=1e-15)[0]
        analytic=q*(.5-q+q*q*np.log1p(1/q))
        assert abs(neutral/analytic-1)<1e-8
        spectral.append([q,pair,pair/q,neutral,neutral/q])
    assert abs(spectral[-1][2]*480*pi**2-1)<1e-5
    assert abs(spectral[-1][-1]-.5)<2e-5
    save(OUT,'spectral','Q_squared pair_delta pair_slope neutral_delta neutral_slope',spectral)


if __name__=='__main__':
    tests()

