"""Supplementary relaxation using an analytic trial as the only background."""
from pathlib import Path
import sys
import numpy as np
import torch
from scipy.optimize import minimize
from phase167 import Space, base, background, grids


class Trial:
    @staticmethod
    def sol(y):
        return base.trial(np.exp(y)/.6)


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    rows = []
    for level in range(3):
        space = Space(Trial, level, level, alternate=True)
        endpoints = []
        for seed in ('sphere', 'fold', 'layer'):
            v = space.start(seed)
            initial, _ = space.evaluate(v)
            res = minimize(space.evaluate, v, jac=True, method='L-BFGS-B',
                           options=dict(maxiter=400, gtol=1e-9, ftol=1e-14, maxls=40))
            endpoints.append((seed, initial, res))
        verify = Space(Trial, level+1, level, space.scale, alternate=True)
        left, right, panels, _, _ = grids[level+1]
        verify.reference = tuple(torch.tensor(a[:, None]) for a in
                                 background().sol(np.linspace(left, right, panels+1)))
        for seed, initial, res in endpoints:
            fine, g = verify.evaluate(res.x)
            row = [level, seed, space.size, initial, int(res.success), res.nit,
                   res.fun, fine, max(abs(g)), *verify.stats]
            rows.append(row)
            print(*row, flush=True)
        del space, verify
    base.save(out, 'independent', 'level seed size initial success iterations energy fine fine_grad Q absQ multipole chord virial', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
