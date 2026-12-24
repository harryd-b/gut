"""Track the 168 outgoing root through Einstein backreaction."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import root
from phase168_pole import solve
from phase169 import base, static, wave, rhs


def pole(sol, k, guess, live=True, fine=False):
    r, angle, length, tol = (3., 1.1, 48., 2e-10) if fine else (2., .9, 32., 2e-8)
    scale = np.exp(sol.y[3, 0])
    length /= max(.02, abs(guess)*scale)
    d = np.exp(1j*angle)
    end = r+d*length

    def background(t, state):
        x = r+d*t
        return d/x*rhs(x, state, k)

    field = solve(background, (0, length), sol.sol(np.log(r)), tol, True)
    def mismatch(arg):
        w = arg*scale
        def inner(y, u):
            x = np.exp(y)
            B, b, D = wave(x, sol.sol(y), k, live)
            return [u[1], (D-2-2*b-(w*x/B)**2)*u[0]-(3+b)*u[1]]

        def outer(t, g):
            x = r+d*t
            B, b, D = wave(x, field(t), k, live)
            return d*np.array([g[1], D*g[0]/x**2-(b/x+2j*w/B)*g[1]])

        u, uy = solve(inner, (sol.x[0], np.log(r)), [1, 0], tol)
        g, gz = solve(outer, (length, 0), [1+1j/(w*end), -1j/(w*end**2)], tol)
        B = wave(r, sol.sol(np.log(r)), k, live)[0]
        return r**2*u*(1j*w*g/B+gz)-r*(2*u+uy)*g

    def equations(pair):
        val = mismatch(complex(*pair))
        return [val.real, val.imag]

    result = root(equations, [guess.real, guess.imag], tol=1e-10)
    arg = complex(*result.x)
    err = abs(mismatch(arg))
    slope = abs(mismatch(arg+1e-6)-mismatch(arg-1e-6))/2e-6
    if not (err/max(slope, 1e-30) < 1e-7 and (arg*d).imag > 0 and arg.imag < 0):
        raise RuntimeError((k, arg, err, slope))
    return arg, err, slope


def run(out, mode):
    ks = np.loadtxt(out/'branch.csv', skiprows=1, delimiter=',')[:, 0]
    live = mode != 'frozen'
    fine = mode == 'fine'
    prev = None
    rows = []
    guess = 1.3944381-.81580824j
    if fine:
        prior = np.atleast_2d(np.loadtxt(out/'live.csv', skiprows=1, delimiter=','))
    for k in ks:
        prev = static(k, prev, fine)
        if fine:
            row = prior[prior[:, 0] == k][0]
            guess = complex(row[4], -row[5])
        scale = np.exp(prev.y[3, 0])
        guess, err, slope = pole(prev, k, guess, live, fine)
        w = scale*guess
        gamma = -w.imag
        row = [k, scale, w.real, gamma, guess.real, -guess.imag,
               w.real/(2*np.pi*gamma), np.exp(-2*np.pi*gamma/w.real),
               .8158082415/gamma, err, slope]
        rows.append(row)
        print(mode, *row[:9], flush=True)
        base.save(out, mode, 'kappa center omega gamma local_omega local_gamma cycles retained time_ratio error slope', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]), sys.argv[2])
