"""Filtered backprojection and line support counterexamples."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import roots_legendre, eval_legendre, beta

out=Path(__file__).resolve().parents[1]/'data'/'phase251'
out.mkdir(parents=True,exist_ok=True)
pi=np.pi
# Unit-mass radial bump (1-r^2)^5, with plane integral B.
B=np.polynomial.Polynomial([1,0,-1])**6/beta(.5,7)
with (out/'support.csv').open('w',newline='') as f:
    rows=csv.writer(f,lineterminator='\n')
    rows.writerow('order r original P2 P2_exact P4_second P4_exact Hilbert_tail'.split())
    for n in (24,48):
        s,w=roots_legendre(n)
        np.testing.assert_allclose(w@B(s),1,atol=1e-13)
        np.testing.assert_allclose(w@B.deriv(2)(s),0,atol=1e-12)
        np.testing.assert_allclose(w@(s*s*B.deriv(2)(s)),2,atol=1e-12)
        for r in (1.5,2.,4.,8.):
            # On the z axis change variable s=r cos(theta).
            def reconstruct(l,der):
                return -(w@(eval_legendre(l,s/r)*B.deriv(2+der)(s)))/(4*pi*r)
            a,b,c=reconstruct(0,0),reconstruct(2,0),reconstruct(4,2)
            h=w@(B(s)/(r-s))/pi
            target=-3/(4*pi*r**3)
            target4=-105/(4*pi*r**5)
            np.testing.assert_allclose([a,b,c],[0,target,target4],atol=1e-11,rtol=0)
            assert h>0
            rows.writerow([n,r,a,b,target,c,target4,h])
