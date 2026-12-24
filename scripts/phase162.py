"""Phase 162. Run from the repository root with Python, SciPy and NumPy."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
from scipy.special import loggamma, spherical_jn

import phase161 as model


def harmonics(out):
    rows = []
    for m in range(1, 13):
        basis = [(m-j-3*k, j, k) for k in (0, 1) for j in range(m-3*k+1)]
        simple = sum(sum(term) == 1 for term in basis)
        assert len(basis) == (2 if m == 1 else 2*m-1)
        assert simple == {1: 2, 3: 1}.get(m, 0)

        def density(w):
            return np.exp(2*m*np.log(2)+2*loggamma(m+1j*w).real-loggamma(2*m))/(2*np.pi)

        def integral(fn):
            return 2*quad(lambda w: fn(w)*density(w), 0, np.inf, epsabs=1e-12,
                          epsrel=1e-12)[0]

        norm = integral(lambda w: 1)
        variance = integral(lambda w: w*w)
        corr = integral(lambda w: np.cos(2*w))
        assert abs(norm-1) < 1e-10 and abs(variance-m/2) < 1e-10
        assert abs(corr-np.cosh(1.)**(-2*m)) < 1e-10
        rows.append([m, len(basis), simple, norm, variance, corr])
    model.save(out, 'weights', 'm dimension generators integral variance corr_at_2', rows)


def shapes(out):
    groups = {}
    with Path('data/phase141_levels.csv').open() as src:
        for row in csv.DictReader(src):
            rank = int(row['rank'])
            if rank <= 3:
                groups.setdefault(row['shape'], {})[rank] = row
    assert len(groups) == 13
    rows = []
    for shape, levels in groups.items():
        assert all(levels[i]['parity'] == '1' for i in (1, 2, 3))
        roots = np.sqrt([float(levels[i]['lambda']) for i in (1, 2, 3)])
        rows.append([shape, *roots, *(roots[1:]/roots[0])])
    model.save(out, 'shapes', 'shape root1 root2 root3 ratio21 ratio31', rows)
    print('max ratios', np.max([r[-2:] for r in rows], axis=0))
    print('targets', np.array([105.6583755, 1776.93])/0.51099895000)


def radial(out):
    z = np.linspace(np.log(1e-5), np.log(320), 701)
    sol = solve_bvp(model.rhs, model.boundary, z, model.trial(np.exp(z)/.45),
                    tol=1e-8, max_nodes=50000)
    assert sol.success and np.all(sol.y[1] < 0)
    roots = [brentq(lambda t: spherical_jn(1, t), j*np.pi, (j+1)*np.pi)
             for j in (1, 2, 3)]
    rows = []
    for radius in (20, 40, 80, 160):
        for h in (.01, .005):
            x = h*np.arange(1, round(radius/h))
            f = sol.sol(np.log(x))[0]
            w = 2*np.cos(2*f)+(model.qp(f)**2-2*model.charge(f)*np.sin(2*f)/np.pi)/x**2

            def scaled(coefficient):
                eig = eigh_tridiagonal(2/h**2+coefficient/x**2, np.full(len(x)-1, -1/h**2),
                                       select='i', select_range=(0, 2), eigvals_only=True)
                assert min(eig) > 0
                return radius*np.sqrt(eig)

            free = scaled(2.)
            assert np.max(abs(free-roots)) < 2e-5
            actual = scaled(w)
            print(radius, h, actual, actual[0]/radius)
            for j, value in enumerate(actual):
                rows.append([radius, h, j+1, value/radius, value, free[j], roots[j]])
    model.save(out, 'radial', 'radius step rank omega scaled free_scaled free_exact', rows)


if __name__ == '__main__':
    output = Path(sys.argv[1])
    output.mkdir(exist_ok=True, parents=True)
    harmonics(output)
    shapes(output)
    radial(output)
