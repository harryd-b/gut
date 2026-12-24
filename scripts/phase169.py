"""Einstein sigma-Maxwell background and constrained radial perturbations."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_bvp, solve_ivp
from scipy.optimize import brentq
from phase168 import base

pi = np.pi
targets = [0., .001, .01] + [i/40 for i in range(1, 21)]


def parts(x, state, k):
    f, v, c, a = state
    n = 1-c
    q, p = base.charge(f), base.qp(f)
    u = 2*np.sin(f)**2+(q/x)**2
    s = np.sin(2*f)+q*p/x**2
    b = (c-k*u)/n
    vy = s/n-(1+b)*v
    return n, u, s, b, vy


def rhs(x, state, k):
    f, v, c, a = state
    n, u, s, b, vy = parts(x, state, k)
    return np.array([v, vy, k*(n*v*v+u)-c, k*v*v])


def wave(x, state, k, live=True):
    f, v, c, a = state
    n, u, s, b, vy = parts(x, state, k)
    w = 2*np.cos(2*f)+(base.qp(f)**2-2*base.charge(f)*np.sin(2*f)/pi)/x**2
    if live:
        w += 2*k*v*(s+n*vy)
    return n*np.exp(a), b, w/n+b


def static(k, prev=None, fine=False):
    y = np.linspace(-12 if fine else -10, 10 if fine else 8, 901 if fine else 601)
    if prev is None:
        guess = np.vstack((base.trial(np.exp(y)/.45), np.zeros((2, len(y)))))
    else:
        guess = prev.sol(np.clip(y, *prev.x[[0, -1]]))
    def bc(l, r):
        return [l[1]-l[0]+pi, l[2]-k*l[1]**2, r[1]+2*r[0], r[3]]
    with np.errstate(all='ignore'):
        sol = solve_bvp(lambda y, z: rhs(np.exp(y), z, k), bc, y, guess,
                        tol=1e-9 if fine else 2e-8, max_nodes=22000)
    if not sol.success or min(1-sol.y[2]) <= 0 or max(sol.y[1]) >= 0:
        raise RuntimeError(sol.message)
    return sol


def measure(sol, k):
    y = np.linspace(*sol.x[[0, -1]], 20001)
    x = np.exp(y)
    f, v, c, a = sol.sol(y)
    n, u, s, b, vy = parts(x, (f, v, c, a), k)
    from scipy.integrate import simpson
    mass = (simpson(x*(n*v*v+u), x=y)+1/x[-1]+2*x[-1]*f[-1]**2+x[0]*v[0]**2)/2
    half = brentq(lambda z: sol.sol(z)[0]-pi/2, y[0], y[-1])
    fh, vh, ch, ah = sol.sol(half)
    # Static zero-energy solution psi=x^2 u. Count nodes, regular origin.
    def jacobi(t, pair):
        _, by, potential = wave(np.exp(t), sol.sol(t), k)
        return [pair[1], (potential-2-2*by)*pair[0]-(3+by)*pair[1]]
    check = solve_ivp(jacobi, y[[0,-1]], [1, 0], t_eval=y, method='DOP853',
                      atol=1e-11, rtol=1e-9, max_step=.1)
    assert check.success
    j = check.y[0]
    return [k, mass, -v[0]/x[0], min(n), np.exp(a[0]), np.exp(ah)*np.sqrt(1-ch),
            np.exp(half), int(np.sum(j[1:]*j[:-1] < 0)), j[-1], max(sol.rms_residuals)]


def branch(out):
    prev, rows = None, []
    for k in targets:
        try:
            prev = static(k, prev)
        except RuntimeError as e:
            print('stopped', k, e)
            break
        row = measure(prev, k)
        print(*row[:-1], flush=True)
        rows.append(row)
    base.save(out, 'branch', 'kappa mass slope min_N center half_clock half_radius nodes jacobi residual', rows)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True, parents=True)
    branch(out)
