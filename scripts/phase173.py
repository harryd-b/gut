"""Flat 4D integrated heat coefficient, evaluated on static unit windings."""
from pathlib import Path
from itertools import permutations
import sys
import numpy as np
from scipy.integrate import simpson
from phase172 import charge, profile, base

pi = np.pi
beta = 2/pi


def epsilon(n):
    a = np.zeros((n,)*n)
    for p in permutations(range(n)):
        a[p] = round(np.linalg.det(np.eye(n)[list(p)]))
    return a


e3 = epsilon(3)
e4 = epsilon(4)


def jets(sol, name, y):
    x = np.exp(y)
    if name == 'unit':
        f, v = sol.sol(y)
        vy = np.sin(2*f)+charge(f)*base.qp(f)/x**2-v
    else:
        m = int(name)
        f = 2*np.arctan(x**(-m))
        v = -m*np.sin(f)
        vy = m*m*np.sin(f)*np.cos(f)
    q = charge(f)
    u, t = v/x, np.sin(f)/x
    p = np.zeros((len(y), 4, 3))
    p[:, 1, 0], p[:, 2, 1], p[:, 3, 2] = u, t, t
    h = np.zeros((len(y), 4, 4, 3))
    h[:, 1, 1, 0] = (vy-v)/x**2
    field = np.zeros((len(y), 4))
    field[:, 1] = -q/x**2
    df = np.zeros((len(y), 4, 4))
    df[:, 1, 1] = (2*q-base.qp(f)*v)/x**3
    for i in (2, 3):
        h[:, 1, i, i-1] = h[:, i, 1, i-1] = (np.cos(f)*u-t)/x
        h[:, i, i, 0] = (u-np.cos(f)*t)/x
        df[:, i, i] = field[:, 1]/x
    return p, h, field, df


def matrices(p, h, field, df):
    # M_i = mixed photon block plus the electric background block.
    n = len(p)
    mix = np.zeros((n, 4, 7, 7), complex)
    elec = np.zeros_like(mix)
    dm = np.zeros((n, 4, 4, 7, 7), complex)
    de = np.zeros_like(dm)
    for mu, i, j, k in permutations(range(4)):
        eps = beta*e4[mu, i, j, k]
        mix[:, i, :3, 3+mu] += .5j*eps*np.cross(p[:, j], p[:, k])
        dm[:, :, i, :3, 3+mu] += 1j*eps*np.cross(h[:, :, j], p[:, None, k])
        if mu == 0:
            # epsilon_(0 i j k) E_i D_j P_k contraction, derivative index j
            a = field[:, i, None]*p[:, k]
            da = (df[:, :, i, None]*p[:, None, k]+field[:, None, i, None]*h[:, :, k])
            elec[:, j, :3, :3] += eps*np.einsum('abc,nc->nab', e3, a)
            de[:, :, j, :3, :3] += eps*np.einsum('abc,nic->niab', e3, da)
    mix[:, :, 3:, :3] = -mix[:, :, :3, 3:].swapaxes(-1, -2)
    dm[:, :, :, 3:, :3] = -dm[:, :, :, :3, 3:].swapaxes(-1, -2)
    assert np.max(abs(np.trace(dm+de, axis1=1, axis2=2))) < 1e-7
    E = np.zeros((n, 7, 7), complex)
    E[:, :3, :3] = p.swapaxes(1, 2)@p-np.sum(p*p, axis=(1, 2))[:, None, None]*np.eye(3)
    R = np.zeros_like(dm)
    outer = np.einsum('nia,njb->nijab', p, p)
    R[:, :, :, :3, :3] = outer-outer.swapaxes(1, 2)
    return E, R, mix, elec, dm, de


def curl(d):
    return d-d.swapaxes(1, 2)


def products(a, b):
    ab = a[:, :, None]@b[:, None, :]
    return sum(ab[:, j, j] for j in range(4))/4, curl(ab)/4


def pair(a, b):
    e, r = a
    f, s = b
    return (.5*np.einsum('nab,nba->n', e, f)
            + np.einsum('nijab,nijba->n', r, s)/12).real


def evaluate(args, direct=False):
    E, R, M, H, dm, dh = matrices(*args)
    if direct:
        e, r = products(M+H, M+H)
        total = E+e, R-.5*curl(dm+dh)+r
        return pair(total, total)
    # Log density, ordered by local derivative weight, before spatial integral.
    zero = np.zeros_like(E)
    mm, hh = products(M, M), products(H, H)
    mh, hm = products(M, H), products(H, M)
    pieces = [(E, R), (zero, -.5*curl(dm)), (mm[0], mm[1]-.5*curl(dh)),
              (mh[0]+hm[0], mh[1]+hm[1]), hh]
    result = np.zeros((len(E), 5))
    for i, a in enumerate(pieces):
        for j, b in enumerate(pieces):
            if (i+j) % 2 == 0:
                result[:, (i+j)//2] += pair(a, b)
    # Split weight six into the two mixed effects and electric background.
    cross = 2*pair(pieces[0], mm)
    derivative = pair(pieces[1], pieces[1])
    electric = 2*pair(pieces[0], (zero, -.5*curl(dh)))
    return np.column_stack([result, cross, derivative, electric])


def checks(sol):
    y = np.linspace(-3, 2, 31)
    args = jets(sol, 'unit', y)
    data = evaluate(args)
    assert np.allclose(data[:, 1], data[:, 5:].sum(axis=1), atol=1e-8)
    for s in (.8, 1., 1.25):
        altered = tuple(a/s**j for a, j in zip(args, (1, 2, 2, 3)))
        assert np.allclose(evaluate(altered, True), data[:, :5]@s**(-np.arange(4, 13, 2.)),
                           rtol=1e-9, atol=1e-8)
    rot = np.linalg.qr(np.random.default_rng(173).normal(size=(3, 3)))[0]
    rot[:, 0] *= np.linalg.det(rot)
    p, h, e, de = args
    assert np.allclose(evaluate((p@rot, h@rot, e, de)), data, rtol=1e-9, atol=1e-8)
    # Rank-one geodesic jet has two transverse potentials -a^2.
    p[:] = 0
    p[:, 1, 0] = 2
    assert np.allclose(evaluate((p, 0*h, 0*e, 0*de), True), 16)
    # Rank-two S2 patch at its north pole. Only d1 T03 = -d1 T30
    # survives (up to orientation), giving four ordered curl entries.
    for a in (.1, .05):
        p[:] = h[:] = 0
        p[:, 1, 0] = p[:, 2, 1] = h[:, 1, 1, 0] = a
        assert np.all(np.linalg.det(p[:, 1:]) == 0)
        row = evaluate((p, h, 0*e, 0*de))
        np.testing.assert_allclose(row[:, 6], beta**2*a**4/6, atol=0)
        assert np.all(row[:, 1] > 0)
    # Radial projection of the electric term and temporal photon mixing.
    p, h, e, de = jets(sol, 'unit', y)
    f = sol.sol(y)[0]
    x = np.exp(y)
    _, _, k, H, _, _ = matrices(p, h, e, de)
    angular = (H[:, 2, 0, 1]+H[:, 3, 0, 2])*np.cos(f)/x
    np.testing.assert_allclose(angular, -beta*charge(f)*np.sin(2*f)/x**4)
    np.testing.assert_allclose(-k[:, 1, 0, 3]**2, base.qp(f)**2/x**4)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    sol = profile()
    checks(sol)
    rows = []
    for name in ('unit', '1', '3', '5'):
        for n, limit in ((601, 7), (1201, 9), (2401, 10)):
            y = np.linspace(-limit, limit, n)
            data = []
            for z in np.array_split(y, 1+n//96):
                args = jets(sol, name, z)
                density = -np.linalg.det(args[0][:, 1:])/(2*pi**2)
                data.append(np.column_stack([evaluate(args), density, density**2]))
            integrals = simpson(np.vstack(data)*(4*pi*np.exp(3*y))[:, None], x=y, axis=0)
            coeff = -integrals[:8]/(16*pi**2)
            degree, j2 = integrals[-2:]
            assert abs(degree-1) < 1e-6
            if name == '1':
                assert abs(coeff[0]+.625) < 1e-7
            rows.append([name, n, limit, *coeff, degree, j2, coeff[1]/j2])
            print(*rows[-1], flush=True)
    base.save(out, 'coefficients', 'profile points limit C1 C3 C5 C7 C9 mix_square mix_derivative electric degree J2 C3_over_J2', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
