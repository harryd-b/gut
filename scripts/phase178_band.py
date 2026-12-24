"""Additional test for narrow poles over the real scan bandwidth."""
from pathlib import Path
import sys
import numpy as np
from phase178_track import problem, profile, base, count


def run(out):
    sol = profile()
    rows = []
    for j in range(2,9):
        for fine in [False,True]:
            n = (48 if fine else 24)*j
            corners = np.array([1,4*j,4*j,1,1],complex)
            corners[:2] *= 1-1j/(18*np.pi)
            k = np.concatenate([np.linspace(a,b,m,endpoint=False)
                                for a,b,m in zip(corners,corners[1:],[n,16,n,16])])
            d = problem(sol,j,fine,True)
            stat = count(d,k)
            print(j,n,*stat,flush=True)
            rows.append([j,n,*stat])
            assert stat[2]<1
    base.save(out,'band','j long_edge_samples winding min_abs max_phase',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
