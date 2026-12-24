"""Real-frequency response across the narrow peaks, and scale audit."""
import sys
from pathlib import Path
from scipy.integrate import solve_ivp
import numpy as np
from phase169 import base, static, wave


def response(sol, k, omega, gamma):
    offsets = np.linspace(-3, 3, 25)
    w = omega+gamma*offsets

    def integrate(rhs, span, init):
        res = solve_ivp(rhs, span, np.ravel(init), method='DOP853', rtol=2e-12,
                        atol=2e-15, max_step=.08)
        assert res.success
        return res.y[:, -1].reshape(2, -1)

    def inner(y, state):
        u, uy = state.reshape(2, -1)
        x = np.exp(y)
        B, b, D = wave(x, sol.sol(y), k)
        return np.r_[uy, (D-2-2*b-(w*x/B)**2)*u-(3+b)*uy]

    def outer(y, state):
        psi, p = state.reshape(2, -1)
        x = np.exp(y)
        B, _, D = wave(x, sol.sol(y), k)
        return np.r_[x*p/B, (B*D/x-w*w*x/B)*psi]

    # p is derivative with respect to tortoise coordinate.
    u, uy = integrate(inner, (-12., 0.), [np.ones_like(w), np.zeros_like(w)])
    p = wave(1, sol.sol(0.), k)[0]*(2*u+uy)
    psi, p = integrate(outer, (0., np.log(100/omega)), [u, p])
    strength = 1/(psi**2+(p/w)**2)
    ratio = strength/strength[len(w)//2]
    expected = 1/(1+offsets**2)
    print(k, 'half heights', ratio[8], ratio[16], 'max deviation', max(abs(ratio-expected)))
    return [[k, *row] for row in zip(offsets, w, strength, ratio, expected)]


def run(out):
    data = np.loadtxt(out/'fine.csv', delimiter=',', skiprows=1)
    prev = None
    rows = []
    for k, _, omega, gamma in data[:, :4]:
        prev = static(k, prev, True)
        if k >= .325:
            rows.extend(response(prev, k, omega, gamma))
    base.save(out, 'real', 'kappa widths frequency strength ratio lorentzian', rows)
    branch = np.loadtxt(out/'branch.csv', delimiter=',', skiprows=1)
    alpha = .0072973525643
    electron = 9.1093837139e-31/2.176434e-8
    print('electron kappa', (electron/branch[0, 1])**2/alpha)
    print('strong mass in Planck units', np.sqrt(alpha*branch[-1, 0])*branch[-1, 1])
    coarse = np.loadtxt(out/'live.csv', delimiter=',', skiprows=1)
    print('max relative refinement change', np.max(abs(coarse[:, 2:4]/data[:, 2:4]-1), axis=0))


if __name__ == '__main__':
    run(Path(sys.argv[1]))
