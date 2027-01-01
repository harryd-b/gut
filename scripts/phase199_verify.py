"""Resolution and infinite-domain dilation checks on the saved field calculation."""
from pathlib import Path
import sys
import numpy as np
from phase198 import coefficients, local, model


def run(out):
    boxes = np.loadtxt(out/'boxes.csv',delimiter=',',skiprows=1)
    spec = np.loadtxt(out/'spectrum.csv',delimiter=',',skiprows=1)
    scale = coefficients(80,24000)
    I,_,f,c = local(scale)
    ref = [I,scale[3][0],f.item(),c.item()]
    # Remove the leading 1/R dependence of the truncated inertia and vertices.
    large = 2*boxes[-1,2:6]-boxes[3,2:6]
    np.testing.assert_allclose(large,ref,rtol=.003)
    checks = []
    for R in (16,32):
        a,b = [spec[(spec[:,0]==R)&(spec[:,1]==h)] for h in (.025,.0125)]
        for coarse,fine in zip(a,b):
            change = abs(coarse[3]/fine[3]-1)
            checks.append([R,fine[2],change,int(change<.01)])
            if fine[2]<=16:
                assert change<.01
    print(large,ref)
    model.save(out,'refinement','radius cutoff relative_change within_one_percent',checks)


if __name__=='__main__':
    run(Path(sys.argv[1]))
