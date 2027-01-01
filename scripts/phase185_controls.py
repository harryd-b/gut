"""Numerical controls and Gaussian propagators for Phase 185."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag, expm, eigh_tridiagonal
from phase184_modular import clock, profile, potential, run


def lattice(sol, h, wall, free):
    x = h*np.arange(1, round(wall/h))
    lam, U = eigh_tridiagonal(2/h**2+potential(sol, x, free),
                              np.full(len(x)-1, -1/h**2))
    assert lam.min() > 0
    probes = np.column_stack([np.maximum(1-((x-r)/b)**2, 0)**5
                              for b in (.2, .15) for r in (.4, 1., 1.6, 2.2)])
    return x, np.sqrt(lam), U, probes/np.linalg.norm(probes, axis=0)


def gaussian(w, F):
    # QR residual measures nu^2 - 1/4 without catastrophic subtraction.
    H, K = F/np.sqrt(2*w[:, None]), F*np.sqrt(w[:, None]/2)
    Q, R = np.linalg.qr(H)
    Z = K@R.T
    residual = Z-Q@(Q.T@Z)
    _, sigma, Vt = np.linalg.svd(residual, full_matrices=False)
    if sigma.min() < 1e-9:
        raise ArithmeticError(float(sigma.min()))
    nu = np.hypot(.5, sigma)
    e = np.log1p((nu+.5)/sigma**2)
    S = (R.T@Vt.T)/np.sqrt(nu)
    T = np.linalg.inv(S)
    A, B = (S*e)@S.T, (T.T*e)@T
    zero = np.zeros_like(A)
    return np.block([[zero, A], [-B, zero]]), S, e, block_diag(H.T@H, K.T@K), sigma.min()


def controls(folder, baseline):
    folder.mkdir(exist_ok=True, parents=True)
    if not baseline.exists():
        run(baseline)
    for name in ('memory', 'curves', 'modular'):
        def read(d):
            return np.loadtxt(d/(name+'.csv'), delimiter=',', skiprows=1)
        np.testing.assert_allclose(read(baseline), read(Path(__file__).resolve().parents[1]/'data/phase184'),
                                   atol=1e-10, rtol=1e-9)
    # A finite chain with a well conditioned thermal covariance.
    n = 20
    lam, U = eigh_tridiagonal(np.full(n, 2.1), -np.ones(n-1))
    w = np.sqrt(lam)
    beta = 1.3
    v = .5/np.tanh(beta*w/2)
    X, Y = (U*(v/w))@U.T, (U*(v*w))@U.T
    O = np.linalg.qr(np.random.default_rng(185).normal(size=(n, n)))[0]
    G, e = clock(X, Y)
    bad, eb = clock(O@X@O.T, O@Y@O.T)
    np.testing.assert_allclose(e, eb, atol=1e-12)
    M = block_diag(O, O)
    np.testing.assert_allclose(bad, M@G@M.T, atol=1e-12)
    t = np.linspace(0, 20, 401)
    ref = np.sin(np.outer(t, w))@(U[0]*U[-1]/w)
    rows = [ref]
    for g in (G, bad):
        rows.append(np.array([expm(g*u/g[0, n])[n-1, n] for u in t]))
    assert max(abs(ref-rows[1])) < 1e-10
    assert max(abs(rows[2][:101])) > .01*max(abs(ref))
    np.savetxt(folder/'thermal.csv', np.column_stack([t, *rows]), delimiter=',',
               header='t,physical,thermal,rotated', comments='')
    # Same vacuum in identical canonical coordinates. Change normal rates only.
    x, w, U, P = lattice(profile(), .005, 18, True)
    F = U.T@P
    t = np.linspace(0, 3, 2401)
    rates = w**2/np.dot(F[:, 0]**2, w)
    assert abs(np.dot(F[:, 0]**2, rates/w)-1) < 1e-12
    weight = F[:, 0]*F[:, 2]/w
    ref, alt = [np.sin(np.outer(t, a))@weight for a in (w, rates)]
    assert max(abs(alt[t < .72])) > .01*max(abs(ref))
    np.savetxt(folder/'vacuum.csv', np.column_stack((t, ref, alt)), delimiter=',',
               header='t,physical,squared_rates', comments='')
    print('controls passed', max(abs(rows[2][:101])), max(abs(alt[t < .72])))


if __name__ == '__main__':
    controls(*map(Path, sys.argv[1:]))
