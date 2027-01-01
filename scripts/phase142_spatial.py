"""Spatial refinement check, independent of the main angular ladder."""
from pathlib import Path
import sys
import numpy as np
from phase142_test import control, write, Field, shapes

if __name__ == '__main__':
    cache, folder = map(Path,sys.argv[1:3])
    for name,d in shapes():
        if name not in sys.argv[3:]:
            continue
        a = Field(name,d,7,cache,True)
        rows = []
        for level in (3,4):
            group = list(control(a,d,level,256))
            rows.extend([[7,*r] for r in group])
            fine = np.array([r for r in group if r[2]==256])
            if level==4:
                error,angular = fine[:,-2:].max(0)
                spatial = abs(fine[:,6:9]-prev).max()
                print(name,'peak, angle, spatial',error,angular,spatial,flush=True)
            prev = fine[:,6:9]
        write(folder,name,'spatial','space s angles t1 t2 t3 c1 c2 c3 error change',rows)
