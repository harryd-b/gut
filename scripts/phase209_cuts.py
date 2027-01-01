"""Check the interaction by moving both half-line entropy cuts."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save
from phase207 import rule, eye, core_measure


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for n in (96,192,384):
        r,w = rule(n)
        shell = core_measure(eye,n)[1]
        # On each axis a shell projects to a uniform signed interval.
        # Integrate the piecewise constant plane densities exactly.
        mu,weight = rule(n)
        for d in (2,4,8):
            area = np.zeros((3,2))
            for u,wt in zip(mu,weight):
                b = d*u/2
                ends = np.r_[-b-r,-b+r,b-r,b+r]
                a = shell/(2*r)
                step = np.r_[a,-a,np.zeros(2*n)]
                order = ends.argsort()
                left,right = ends[order][:-1],ends[order][1:]
                p1 = np.cumsum(step[order])[:-1]
                p2 = np.cumsum(np.roll(step,2*n)[order])[:-1]
                # Subtract self terms at the level of the integrand.
                cross = np.pi*((p1+p2)**2-p1**2-p2**2)
                opposite = np.pi*((p1-p2)**2-p1**2-p2**2)
                assert np.max(abs(opposite+cross)) < 1.e-10
                for i,t in enumerate((-.4,0.,.7)):
                    def entropy(cut):
                        plus = np.maximum(right-cut,0)**2-np.maximum(left-cut,0)**2
                        minus = np.maximum(cut-left,0)**2-np.maximum(cut-right,0)**2
                        return np.array([minus @ cross,plus @ cross])/2
                    h = .01
                    area[i] += wt*(entropy(t+h)-entropy(t-h))/(4*np.pi*h)
            for t,(L,R) in zip((-.4,0.,.7),area):
                for sign in (1,-1):
                    rows.append([n,d,t,sign,sign*L,sign*R,sign*(L-R),abs(2*d*(L-R)-1)])
            assert np.ptp(area[:,0]-area[:,1]) < 1.e-10
            if n == 384:
                assert np.max(abs(2*d*(area[:,0]-area[:,1])-1)) < .001
    save(out,'cuts','grid d cut sign left_slope right_slope difference relative_error',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
