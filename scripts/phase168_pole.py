"""Supplementary outgoing root and pulse prediction, after the real-axis scan."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from phase168 import profile, base


def solve(fun, interval, state, tol, dense=False):
    ans = solve_ivp(fun, interval, np.asarray(state, complex), method='DOP853',
                    rtol=tol, atol=tol*.01, dense_output=dense)
    if not ans.success:
        raise RuntimeError(ans.message)
    return ans.sol if dense else ans.y[:, -1]


def w(f, x):
    return 2*np.cos(2*f)+(base.qp(f)**2-2*base.charge(f)*np.sin(2*f)/np.pi)/x**2


def test(sol, radius, angle, length, tol):
    d = np.exp(1j*angle)
    end = radius+d*length

    def background(t, pair):
        z = radius+d*t
        f, v = pair
        return d/z*np.array([v, np.sin(2*f)+base.charge(f)*base.qp(f)/z**2-v])

    field = solve(background, (0, length), sol.sol(np.log(radius)), tol, True)

    def mismatch(k, free=False):
        def inner(y, u):
            x = np.exp(y)
            potential = 2 if free else w(sol.sol(y)[0], x)
            return [u[1], (potential-2-(k*x)**2)*u[0]-3*u[1]]

        def outer(t, g):
            z = radius+d*t
            potential = 2 if free else w(field(t)[0], z)
            return d*np.array([g[1], potential*g[0]/z**2-2j*k*g[1]])

        u, uy = solve(inner, (-13, np.log(radius)), [1, 0], tol)
        g, gz = solve(outer, (length, 0), [1+1j/(k*end), -1j/(k*end**2)], tol)
        return radius**2*u*(1j*k*g+gz)-radius*(2*u+uy)*g

    def equations(pair):
        value = mismatch(complex(*pair))
        return value.real, value.imag

    result = root(equations, [1.4, -.8], tol=1e-9)
    k = complex(*result.x)
    error = abs(mismatch(k))
    slope = abs(mismatch(k+1e-5)-mismatch(k-1e-5))/2e-5
    free = abs(mismatch(k, True))
    print(radius, angle, length, tol, k, error, slope, free, flush=True)
    assert error < 1e-7 and slope > 1e-4 and free > 1e-4 and (k*d).imag > 0
    return [radius, angle, length, tol, k.real, -k.imag, error, slope, free]


def predict(out, omega, gamma):
    data = np.loadtxt(out/'pulses.csv', delimiter=',', skiprows=1)
    rows = []
    for h in (.005, .0025):
        for a in (.8, 1.2):
            t, signal = data[(data[:, 0] == h) & (data[:, 2] == a) & (data[:, 3] == 0), 4:6].T
            basis = np.stack([np.cos(omega*t), np.sin(omega*t)], axis=1)*np.exp(-gamma*t[:, None])
            train = (t >= 3) & (t < 6)
            coeff = np.linalg.lstsq(basis[train], signal[train], rcond=None)[0]
            for start, end in ((3, 6), (6, 12), (12, 18)):
                mask = (t >= start) & (t < end)
                err = np.linalg.norm((signal-basis@coeff)[mask])/np.linalg.norm(signal[mask])
                rows.append([h, a, start, end, *coeff, err])
                print(h, a, start, end, err)
    base.save(out, 'prediction', 'step width start end cosine sine relative_error', rows)


def run(out):
    sol = profile()
    rows = [test(sol, r, a, length, tol) for tol in (1e-8, 1e-10)
            for r in (2., 3.) for a in (.85, 1.1) for length in (20., 40.)]
    base.save(out, 'roots', 'radius angle length tolerance omega gamma mismatch slope free_mismatch', rows)
    predict(out, *rows[0][4:6])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
