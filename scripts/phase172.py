"""One radial loop in fixed length units, without fitted masses."""
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import simpson
from scipy.linalg import eigh_tridiagonal
from phase168 import profile, base

pi = np.pi
scales = (.8, 1., 1.25)


def charge(f):
    u = pi-f
    return np.where(abs(u) < .01, (2/3-2*u**2/15+4*u**4/315)*u**3/pi, base.charge(f))


def terms(f):
    q = charge(f)
    p = base.qp(f)
    pp = -2*np.sin(2*f)/pi
    ppp = -4*np.cos(2*f)/pi
    p4 = 8*np.sin(2*f)/pi
    z = p*p+q*pp
    dz = 3*p*pp+q*ppp
    ddz = 3*pp*pp+4*p*ppp+q*p4
    return q, p, z, dz, ddz


def potential(f, x):
    return -4*np.sin(f)**2/x**2, terms(f)[2]/x**4


def continuum(sol, out):
    rows = []
    for left in (-9., -11., -13.):
        y = np.linspace(left, 10, 40001)
        x = np.exp(y)
        for name in ('unit', 'trial'):
            f, v = sol.sol(y) if name == 'unit' else (2*np.arctan(1/x), -2*x/(1+x*x))
            k = -v[0]/x[0]
            a, b = potential(f, x)
            # A and B include 1/(4 pi), with leading omitted origin integrals.
            A = (simpson(x*a, x=y)-4*k*k*x[0])/(4*pi)
            B = (simpson(x*b, x=y)+20*k**4*x[0]/(3*pi**2))/(4*pi)
            i2, ic = base.energies(y, (f, v))
            if name == 'trial':
                # The analytic profile falls as 2/x, unlike the 161 solution.
                i2 += 12/x[-1]-2*x[-1]*f[-1]**2
                assert abs(i2-3*pi) < 1e-9 and abs(ic-5/(2*pi)) < 1e-9
            rows.append([name, left, A, B, i2, ic, 8*B, B*(.8**3+1.25**3-.8-1.25)])
            if name == 'unit':
                constants = A, B, i2, ic
    assert abs(rows[-1][2]+1) < 1e-8 and rows[-1][3] > 2/pi**2
    base.save(out, 'bulk', 'profile log_min A B I2 IC residual_curvature contrast', rows)
    print('bulk', rows[-2:])
    return constants


def local(sol, constants, out):
    A, B, i2, ic = constants
    mismatch = B/i2+(A+2*B)/ic
    rows = []
    for x in (.02, .05, .1, .2, .365275495, .4, .6, 1., 2., 4.):
        f = sol.sol(np.log(x))[0]
        q, p, z, dz, ddz = terms(f)
        wf = -4*np.sin(2*f)+dz/x**2
        wff = -8*np.cos(2*f)+ddz/x**2
        force = (wf/(4*pi)-2*mismatch*q*p)/x**2
        shift = (wff/(4*pi)-2*mismatch*z)/x**4
        rows.append([x, f, 2*np.cos(2*f)/x**2+z/x**4, force, shift])
    base.save(out, 'local', 'x F V residual_gradient scaled_potential_shift', rows)


def frequencies(x, delta, h):
    eigen = eigh_tridiagonal(2/h**2+2/x**2+delta,
                             np.full(len(x)-1, -1/h**2), eigvals_only=True,
                             lapack_driver='sterf')
    return eigen[0], np.sqrt(np.maximum(0, eigen))


def trace(sol, out):
    rows, contrasts = [], []
    for wall in (8., 12.):
        previous = {}
        prior = None
        for h in (.04, .02, .01, .005, .0025, .00125):
            x = h*np.arange(1, round(wall/h))
            _, free = frequencies(x, 0., h)
            vals, logs = [], []
            for scale in scales:
                f = sol.sol(np.log(x/scale))[0]
                a, b = potential(f, x)
                eig, freq = frequencies(x, a+b, h)
                if eig <= 0:
                    raise ValueError(('nonpositive', wall, h, scale, eig))
                energy = .5*np.sum(freq-free)
                y = np.linspace(-13., np.log(wall), 30001)
                r = np.exp(y)
                f0, v0 = sol.sol(y-np.log(scale))
                aa, bb = potential(f0, r)
                k = -v0[0]/r[0]
                log = (simpson(r*(aa+bb), x=y)+r[0]*(-4*k*k+20*k**4/(3*pi*pi)))/(4*pi)
                change = (energy-previous[scale])/np.log(2) if scale in previous else ''
                rows.append([wall, h, scale, eig, energy, log, change, energy-log*np.log(1/h)])
                vals.append(energy)
                logs.append(log)
                previous[scale] = energy
            coeff = np.array([1., -2.05, 1.])
            val, log = coeff@vals, coeff@logs
            contrast = [wall, h, val, log, (val-prior)/np.log(2) if prior is not None else '',
                        val-log*np.log(1/h), val-log*np.log(.5/h)]
            contrasts.append(contrast)
            print('contrast', *contrast, flush=True)
            prior = val
    base.save(out, 'trace', 'wall h scale lowest bare coefficient increment subtracted', rows)
    base.save(out, 'contrast', 'wall h bare coefficient increment reference1 reference2', contrasts)


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    sol = profile()
    constants = continuum(sol, out)
    local(sol, constants, out)
    trace(sol, out)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
