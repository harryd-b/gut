"""Exploratory: do the reversal of gravity and the soft radial direction coincide?"""
from phase284stability import *
from types import SimpleNamespace
from scipy.optimize import brentq, minimize_scalar
from functools import lru_cache
seed=SimpleNamespace(sol=load('A'))
@lru_cache(None)
def run(t):
    sol=step(.25,k,5e-5,80,2e-8,seed,t)
    g=sol.p[0]
    assert sol.success
    return sol.sol,g
def low(t,n):
    z,g=run(t)
    return hessian('A',40,n,True,z,g)[0][0]
if __name__=='__main__':
    rows=[]
    for t in np.linspace(.16,.25,19):
        sol,g=run(t)
        rows.append(dict(lapse=t,kappa=g,coarse=low(t,900),fine=low(t,1800)))
    top=minimize_scalar(lambda t:-run(t)[1],bounds=(.18,.22),method='bounded',options={'xatol':1e-7})
    save('fold',rows)
    pts=[]
    for n in (900,1800,3600):
        z=brentq(lambda t:low(t,n),.18,.22,xtol=1e-8)
        row=dict(n=n,root=z,kappa=run(z)[1],peakLapse=top.x,peakGravity=-top.fun,offset=z-top.x)
        print(row,flush=True)
        pts.append(row)
    save('turning',pts)
