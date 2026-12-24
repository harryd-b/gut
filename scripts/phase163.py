"""Phase 163. Independent angular matrix checks, with curvature radius one."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import expm


def check(m, depth):
    k = np.arange(depth) + m
    n = np.arange(depth-1)
    up = np.diag(np.sqrt((n+1)*(2*m+n))/2, -1)
    x = up-up.T
    v = np.diag(1j*k)
    h = v@x-x@v
    u = np.eye(depth)[:, 0]
    kinetic = -x@x
    mean = u@kinetic@u
    residual = np.linalg.norm(kinetic@u-mean*u)**2
    transported = expm(x)@u
    errors = [abs(mean-m/2), abs(residual-m*(2*m+1)/4),
              abs(transported[0]-np.cosh(.5)**(-2*m)),
              np.max(abs((x@h-h@x+v)[:, :-1]))]
    for b in (-1, .25, 1, 4):
        d = kinetic-h@h-b*v@v
        expected = m-m*m+(1+b)*k**2
        comm = x@d-d@x
        norm2 = np.linalg.norm(comm@u)**2
        w2 = np.vdot(u, d@u).real
        wave = np.cos(np.sqrt(w2))*u if b > 0 else None
        # At T=1 evolve zero-velocity data using the computed wave matrix.
        if wave is not None:
            eig, basis = np.linalg.eigh(d[:-1, :-1])
            assert min(eig) > 0
            evolved = basis@(np.cos(np.sqrt(eig))*(basis.conj().T@u[:-1]))
            assert np.linalg.norm(evolved-wave[:-1]) < 1e-10
        error = max(*errors, np.max(abs((d-np.diag(expected))[:, :-1])),
                    abs(norm2-m/2*(1+b)**2*(2*m+1)**2)/(1+norm2))
        assert error < 1e-9, (m, depth, b, error)
        yield (depth, m, b, mean, residual, transported[0], w2, norm2, error)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    rows = [r for depth in (64, 128) for m in range(1, 13) for r in check(m, depth)]
    with (out/'operators.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow('depth m b mean residual2 correlation wave_eigenvalue commutator2 error'.split())
        writer.writerows(rows)
    print(len(rows), 'checks, max error', max(r[-1] for r in rows))
    for b in (.25, 1, 4):
        freq = np.sqrt([r[6] for r in rows if r[0] == 128 and r[2] == b])
        print(b, freq[:3], freq[:3]/freq[0])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
