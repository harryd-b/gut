"""Range and support checks for the Phase 209 spatial readout."""
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial import Polynomial
from phase161 import save
from phase207 import eye, rule

# Plane marginal of a radial density proportional to (1-r^2)^3 on the unit ball.
poly = Polynomial([1,0,-1])**4
primitive = poly.integ()
norm = primitive(1)-primitive(-1)


def p(s):
    return np.maximum(1-s*s,0)**4/norm


def F(s):
    return (primitive(np.clip(s,-1,1))-primitive(-1))/norm


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,slabs = [],[]
    a = np.array([.25,-.125,.375])
    for N in (512,1024,2048):
        s = np.linspace(-4,4,N+1)
        ds = s[1]-s[0]
        # Neutral signed pair translated as a whole. Work on three
        # unoriented axes and their opposites with equal weights.
        for label in ('same_line_shift','space_translation'):
            defects,omega,energies = [],[],[]
            for axis in eye:
                shift = .25 if label=='same_line_shift' else axis @ a
                reverse = .25 if label=='same_line_shift' else -axis @ a
                b = axis @ np.array([.6,.8,1.])
                x,y = s-shift,-s-reverse
                j = p(x-b)-p(x+b)
                reflected = p(y+b)-p(y-b)
                defects.append(ds*np.sum((j-reflected)**2))
                energies.append(ds*np.sum(j*j)/2)
                for c in (b,-b):
                    # Two neutral primitives on the same axis, separated
                    # by a physical displacement whose projection is c/2.
                    h = F(s-c)-F(s+c)
                    kprime = p(s-1.5*c)-p(s+.5*c)
                    omega.append(ds*(h @ kprime))
            defect = np.sqrt(sum(defects)/(2*sum(energies)))
            assert max(abs(x) for x in omega) > .01 and abs(sum(omega)) < 1.e-11
            assert (defect > .1 if label=='same_line_shift' else defect < 1.e-11)
            rows.append([N,label,defect,np.mean(energies),omega[0],np.mean(omega)])
    for width in (0.,.25):
        u,w = rule(128)
        def h(t):
            return w @ F(t-width*(2*u-1))
        def slab(l,r):
            return h(r)-h(l)
        leak = slab(1.,1.25)
        residual = slab(-2.,2.)-slab(-2.,.125)-slab(.125,2.)
        assert abs(residual)<1.e-12 and (leak>1.e-6 if width else abs(leak)<1.e-12)
        slabs.append([width,slab(-2.,2.),residual,leak])
    save(out,'access','grid shift reflection_error mean_P one_pairing mean_pairing',rows)
    save(out,'slabs','halfwidth total split_residual empty_slab',slabs)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
