"""Phase 166. Local angular index, translation identity and degree bounds."""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad, simpson, solve_bvp
from scipy.linalg import eig_banded

import phase161 as model

pi = np.pi


def bounds(out):
    def trial(t):
        return 2*np.arctan(1/t)

    grad = quad(lambda t: 12*t*t/(1+t*t)**2, 0, np.inf)[0]
    electric = quad(lambda t: (model.charge(trial(t))/t)**2, 0, np.inf)[0]
    upper = np.sqrt(grad*electric)
    assert abs(upper-np.sqrt(7.5)) < 1e-10
    rows = []
    for n in range(1, 5):
        radial = quad(lambda f: n-1+model.charge(f), 0, n*pi)[0]
        assert abs(radial-pi*n*n/2) < 1e-10
        rows.append([n, n*pi/2, radial, n*upper, radial-n*upper])
    print('bounds', rows)
    model.save(out, 'bounds', 'degree universal_floor radial_floor separated_trial difference', rows)


def profile():
    z = np.linspace(-14, 11, 1201)
    sol = solve_bvp(model.rhs, model.boundary, z, model.trial(np.exp(z)/.45),
                    tol=1e-9, max_nodes=50000)
    if not sol.success or not np.all(sol.y[1] < 0):
        raise RuntimeError(sol.message)
    return sol


def coefficients(sol, y):
    x = np.exp(y)
    f, v = sol.sol(y)
    s = np.sin(f)
    q = model.charge(f)
    p = model.qp(f)
    S = np.sin(2*f)+q*p/x**2
    W = 2*np.cos(2*f)-2*q*np.sin(2*f)/(pi*x**2)
    return x, f, v, s, p, S, W


def translation(sol, count, left):
    y = np.linspace(left, 11, count)
    x, f, v, s, p, S, W = coefficients(sol, y)
    a, b = v/x, 1/x
    ay = (S-2*v)/x
    local = simpson(x*(ay**2+(2+W)*a*a+2*s*s*b*b-4*S*a*b), x=y)
    coulomb = simpson((p*a)**2/x, x=y)
    # F=pi-k x+O(x^3) gives -2 k^2 in the local dx integrand.
    missing = -2*a[0]**2*x[0]
    residual = local+coulomb+missing
    print('translation', count, left, local+coulomb, missing, residual)
    assert abs(residual) < 1e-7
    return [count, left, local, coulomb, local+coulomb, missing, residual, max(abs(S/s))]


def levels(sol, left, right, h, wall, ell):
    # Interleave u,v at each cell centre. Reflect equal or opposite
    # values across each wall for Neumann or Dirichlet conditions.
    y = left + h*(np.arange(round((right-left)/h))+.5)
    x, f, v, s, p, S, W = coefficients(sol, y)
    L = ell*(ell+1)
    a = np.zeros((3, 2*len(y)))
    a[0, 0::2] = L+.25+W
    a[0, 1::2] = L-1.75+S/np.tan(f)-v*v
    a[0] += 2/h**2
    a[0, [0, 1, -2, -1]] += (1 if wall == 'D' else -1)/h**2
    a[1, ::2] = -np.sqrt(L)*S/s
    a[2, :-2] = -1/h**2
    eig = eig_banded(a, lower=True, eigvals_only=True, select='i', select_range=(0, 2))
    return [left, right, h, wall, ell, *eig]


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    bounds(out)
    sol = profile()
    tests = [translation(sol, n, left) for n in (5001, 10001, 20001)
             for left in (-10, -12, -14)]
    model.save(out, 'translation', 'points left local coulomb raw inner_tail corrected max_ratio', tests)
    rows = []
    for left, right in [(-8, 6), (-12, 10)]:
        for h in (.04, .02, .01):
            for wall in ('N', 'D'):
                for ell in (1, 2, 3, 4):
                    row = levels(sol, left, right, h, wall, ell)
                    rows.append(row)
                    if h == .01:
                        print(*row)
    model.save(out, 'levels', 'left right step wall ell lowest second third', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
