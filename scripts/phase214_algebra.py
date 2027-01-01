"""Check neutral clocks, sector shifts and the global conformal bracket."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save


def basis(left, k=1, top=6):
    if k>top:
        yield ()
        return
    for count in range(left//k+1):
        for rest in basis(left-count*k,k+1,top):
            yield (count,)+rest


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    states = list(basis(6))
    level = np.array([sum(k*n for k,n in enumerate(s,1)) for s in states])
    keep = level<=5
    assert list(np.bincount(level))==[1,1,2,3,5,7,11]
    creation = []
    for i in range(6):
        mat = np.zeros((len(states),len(states)))
        for j,s in enumerate(states):
            if level[j]+i+1<=6:
                dest = list(s)
                dest[i] += 1
                mat[states.index(tuple(dest)),j] = np.sqrt((i+1)*dest[i])
        creation.append(mat)
    rows = []
    for R in (1.,np.sqrt(2.),np.sqrt(2*np.pi)):
        for n in (-2,-1,0,1,2):
            q = n/R
            up = q*creation[0]+sum(a @ b.T for a,b in zip(creation[1:],creation))
            bracket = up.T @ up - up @ up.T
            for t in (.5,1.,2.):
                energy = level+t*q*q/2
                comm = energy[:,None]-energy[None,:]
                neutral = max(np.max(abs((comm-k)*a)) for k,a in enumerate(creation,1))
                defect = (bracket-2*np.diag(energy))[:,keep]
                target = (1-t)*q*q*np.eye(len(states))[:,keep]
                assert neutral<1.e-12 and np.max(abs(defect-target))<1.e-12
                shift = t*((n+1)**2-n*n)/(2*R*R)
                rows.append([R,n,t,energy[0],shift,neutral,np.max(abs(defect))])
    save(out,'algebra','R n sector_multiplier ground shift_gap neutral_error conformal_error',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
