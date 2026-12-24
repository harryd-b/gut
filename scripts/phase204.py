"""Static translation, boost and weak metric controls in units of |g| f."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from phase168 import profile,base
from phase172 import charge

L = np.sqrt(2.)


def fields(sol,x):
    F,V = sol.sol(np.log(x))
    S = np.sin(F)
    p,q = base.qp(F),charge(F)
    T = np.array([-V,-L*S,L*q/x])
    source = np.array([-p/x,-L*p*V/(x*S),np.zeros_like(x)])
    return T,source


def taper(x):
    # External scalar potential -E z f(r) with a smooth annulus.
    r = np.clip((x-4)/4,0,1)
    return 1-r**3*(10-15*r+6*r*r), -30*r*r*(1-r)**2/4


def force(x,source):
    f,df = taper(x)
    return source*np.array([f+x*df,f,f])


def static(sol,n):
    y = np.linspace(-12,10,n)
    x = np.exp(y)
    F,V = sol.sol(y)
    p,q = base.qp(F),charge(F)
    T,S = fields(sol,x)
    def integral(a):
        return simpson(a*x,x=y)
    scalar = integral((V**2+2*np.sin(F)**2)/2)
    electric = integral(.5*(q/x)**2)+.5/x[-1]
    rest = scalar+electric
    stress = (electric-scalar)/3
    kinetic = (integral(np.sum(T*T,axis=0))+2/x[-1])/3
    uniform = integral(np.sum(T*S,axis=0))/3
    overlap = integral(np.sum(T*force(x,S),axis=0))/3
    f,df = taper(x)
    direct = integral(p*V/x*(f+x*df/3))
    gravity = 2*electric
    np.testing.assert_allclose([kinetic,gravity,uniform,overlap],[rest,rest,1,direct],
                               rtol=1e-8)
    return [n,scalar,electric,rest,stress,kinetic,uniform,direct,gravity]


def boosts(M,stress):
    rows = []
    # Fields in the lab. Use the inverse transform of the rest-frame force.
    for v in [-.99,-.6,0.,.6,.99]:
        gamma = 1/np.sqrt(1-v*v)
        E = gamma*(M+v*v*stress)
        P = gamma*v*(M+stress)
        Ex,Ey,Bz = .2,.3,.5
        fx_rest = Ex
        fy_rest = gamma*(Ey-v*Bz)
        # Lorentz-transform (0,fx_rest,fy_rest) then divide by gamma.
        power,fx,fy = v*fx_rest,fx_rest,fy_rest/gamma
        np.testing.assert_allclose([E*E-P*P,power,fx,fy],
                                   [M*M,v*Ex,Ex,Ey-v*Bz],atol=1e-8,rtol=1e-8)
        rows.append([v,E,P,E**2-P**2-M**2,power,fx,fy])
    return rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows = [static(sol,n) for n in (40001,80001)]
    base.save(out,'mass','nodes scalar electric rest stress translation uniform tapered weak_gravity',rows)
    base.save(out,'boost','speed energy momentum invariant_error power Fx Fy',boosts(*rows[-1][3:5]))
    print(rows[-1])


if __name__=='__main__':
    run(Path(sys.argv[1]))
