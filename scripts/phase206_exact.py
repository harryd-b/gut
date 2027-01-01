"""Local charge preservation. A transverse crossing predicts delta^(-1/3)
shell energy since dF/dy scales as distance^(-2/3)."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import simpson
from phase206 import profile,save

pi = np.pi


def volume(a):
    if abs(a)<.01:
        return a**3*(2/3-2*a*a/15+4*a**4/315)/pi
    return (a-.5*np.sin(2*a))/pi


def angle(v):
    nearest = round(v)
    delta = v-nearest
    if delta==0:
        return nearest*pi
    return nearest*pi+brentq(lambda a:volume(a)-delta,-pi,pi,xtol=1e-14)


def shell(y,name):
    p = profile(y,name)
    Q = 2 if name=='double' else 1
    F = np.array([angle(v) for v in Q-p])
    flux = Q-(F-.5*np.sin(2*F))/pi
    err = max(abs(flux-p))
    assert err<1e-12
    V = np.gradient(F,y,edge_order=2)
    gradient = simpson(np.exp(y)*V**2,x=y)
    return err,gradient


def run(out):
    root = brentq(lambda y:profile(y,'double')-1,-1,1)
    assert (profile(root+1e-5,'double')-profile(root-1e-5,'double'))/2e-5>1
    local,cross = [],[]
    for n in (4001,8001):
        err,gradient = shell(np.linspace(-4,4,n),'plus')
        local.append([n,err,gradient])
        previous = None
        for d in [1e-3,1e-4,1e-5,1e-6,1e-7]:
            err,g = shell(root+np.linspace(d,2*d,n),'double')
            slope = np.log10(g/previous) if previous else np.nan
            cross.append([n,d,err,g,slope])
            previous = g
        assert abs(slope-1/3)<.001
    assert abs(local[0][2]/local[1][2]-1)<.001
    save(out,'exact','samples max_error gradient',local)
    save(out,'crossing','samples distance max_error gradient exponent',cross)


if __name__=='__main__':
    run(Path(sys.argv[1]))
