"""Signed displacement readout on the Phase 138 log interval."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from scipy.special import expit
from phase161 import save


def step(t):
    # C-infinity step supported in derivative on [-1,1].
    u = np.clip(t,-1+1.e-8,1-1.e-8)
    return expit(2*u/(1-u*u))


def profile(y,name):
    basic = .4*step((y+.3)/.6)+.6*step(y/.75)
    if name=='shift':
        return step((y-.75)/1.4)
    if name=='shape':
        return .35*step((y+.5)/.4)+.65*step((y-.35)/.5)
    if name=='neutral':
        return basic-step(y-1)
    if name=='double':
        return 2*basic
    if name=='minus':
        return -basic
    if name=='mirror':
        return profile(-y,'plus')
    if name=='plus':
        return basic
    raise ValueError(name)


def decode(y,k,s):
    # No endpoint values or charge labels. The support lies inside [-5,5].
    # f=y on the support and smooth compact outside it.
    f = y*step(6-np.abs(y))
    return -simpson(k*np.gradient(f,y,edge_order=2),x=y)/s


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for n in (4001,8001):
        y = np.linspace(-7,7,n)
        for s in [-1.25,.25,1.25]:
            norms = []
            for name in ['plus','minus','mirror','shift','shape','neutral','double']:
                p = profile(y,name)
                k = profile(y-s,name)-p
                read = decode(y,k,s)
                norm = simpson(k*k,x=y)
                assert abs(read-(p[-1]-p[0]))<1e-6
                norms.append(norm)
                rows.append([n,s,name,p[-1]-p[0],read,norm])
            np.testing.assert_allclose(norms[:3],norms[0],atol=1e-8)
            assert np.max(abs(profile(-y,'plus')-(1-profile(y,'plus'))))>.05
    save(out,'modular','cells step profile jump readout displacement_L2_squared',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
