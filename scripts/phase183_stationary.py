"""Necessary condition for a position-weighted physical Hamiltonian."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.linalg import eigh_tridiagonal
from phase171 import profile, potential, base


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows = []
    def V(x):
        return potential(sol,np.array([x]),False)[0]
    zeros = [brentq(V,.35,.48),brentq(V,.48,2)]
    print('potential',V(.35),V(.48),V(2),'roots',zeros,flush=True)
    for h in [.02,.01,.005]:
        for wall in [12,18]:
            x = np.arange(1,round(wall/h))*h
            for free in [True,False]:
                d = potential(sol,x,free)+2/h**2
                lam,U = eigh_tridiagonal(d,np.full(len(x)-1,-1/h**2))
                assert min(lam)>0
                p = np.array([.2,.4,.6])
                idx = np.rint(p/h).astype(int)-1
                deriv = (U[idx-2]-8*U[idx-1]+8*U[idx+1]-U[idx+2])/(12*h)
                dx = (deriv/(2*h*np.sqrt(lam)))@U[idx].T
                ratios = [-dx[j,i]/dx[i,j] for i,j in [(0,1),(1,2),(2,0)]]
                rows.append([h,wall,int(free),*ratios,np.prod(ratios)])
                print(*rows[-1],flush=True)
    base.save(out,'stationarity','step wall free ratio12 ratio23 ratio31 product',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
