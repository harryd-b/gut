"""Gaussian radial fluctuations around the Phase 161 charged solution."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal, eigvalsh
from phase168 import profile, potential, base


def stats(X, P):
    # X P is similar to L^T P L for X=L L^T.
    L = np.linalg.cholesky(X)
    nu = np.sqrt(eigvalsh(L.T@P@L))
    assert nu.min() > .5-1e-9
    n = nu[nu > .5+1e-12]-.5
    return float(np.sum((1+n)*np.log1p(n)-n*np.log(n))), np.log1p(1/n.max())


def normalize(f):
    return f/np.linalg.norm(f)


def ground(sol, h, R, free, rows):
    x = h*np.arange(1, round(R/h))
    V = potential(sol, x, free)
    D = V+2/h**2
    lam, U = eigh_tridiagonal(D, np.full(len(x)-1, -1/h**2))
    assert lam[0] > 0
    w = np.sqrt(lam)
    m = round(2/h)
    A = U[:m]
    X = (A/(2*w))@A.T
    P = (A*(w/2))@A.T
    assert np.max(abs((A/(2*w))@((w/2)[:, None]*A.T)-np.eye(m)/4)) < 1e-9
    f = normalize(x*x*np.maximum(1-(x/.8)**2, 0)**5)
    g = normalize(np.maximum(1-((x-1.6)/.4)**2, 0)**5)
    b = U.T@f
    d = U.T@g
    corr = (b/w@d)/np.sqrt((b/w@b)*(d/w@d))
    for radius in (.5, 1., 2.):
        # Interpolate the two neighboring cut midpoints to the named radius.
        cut = radius/h-.5
        j = int(np.floor(cut))
        values = np.array([stats(X[:i, :i], P[:i, :i]) for i in (j, j+1)])
        entropy, spacing = np.array([1-(cut-j), cut-j])@values
        rows['cuts'].append([R, h, int(free), radius, entropy, spacing, corr])
    i = round(.4/h)-1
    rows['local'].append([R, h, int(free), X[i, i]/h, b/w@b/2, b*w@b/2])
    times = np.arange(121)/10
    c = np.cos(np.outer(w, times))
    s = np.sin(np.outer(w, times))
    # Columns evolve (f,0), (X f,0), (0,f), (0,P f).
    Q = np.stack([b[:, None]*c, (b/(2*w))[:, None]*c,
                  (b/w)[:, None]*s, (b/2)[:, None]*s], axis=2)
    M = np.stack([-b[:, None]*w[:, None]*s, -b[:, None]*s/2,
                  b[:, None]*c, (b*w/2)[:, None]*c], axis=2)
    q = (A@Q.reshape(len(x), -1)).reshape(m, len(times), 4)
    p = (A@M.reshape(len(x), -1)).reshape(m, len(times), 4)
    dq = np.diff(q, axis=0, prepend=np.zeros_like(q[:1]))/h
    # Ground expectation of a local smooth detector and the retarded kernel.
    variance = b/w@b/2
    response = d@Q[:, :, 2]
    for factor in (2., .5):
        r, t = factor-1, 1/factor-1
        C = np.array([[r*r*variance, r, 0, 0], [r, 0, 0, 0],
                      [0, 0, t*t*(b*w@b/2), t], [0, 0, t, 0]])
        def contract(a):
            return ((a@C)*a).sum(axis=-1)
        energy = .5*(contract(p)+contract(dq)+V[:m, None]*contract(q)).sum(axis=0)
        total = .5*(contract(M)+lam[:, None]*contract(Q)).sum(axis=0)
        assert total[0] > 0 and max(abs(total/total[0]-1)) < 1e-8
        assert abs(energy[0]/total[0]-1) < 1e-8
        detector = np.einsum('i,itk->tk', f[:m], q)
        var = variance+contract(detector)
        assert abs(var[0]/variance-factor**2) < 1e-8
        # Symplectic squeeze leaves the impulse commutator unchanged.
        back = (d*b/w)@s
        pulled = (d/w)[:, None]*s
        left = pulled+t*b[:, None]*(b@pulled)[None, :]
        right = b+r*b*(b@b)
        assert np.max(abs(left.T@right-back)) < 1e-9
        assert np.max(abs(response-back)) < 1e-9
        for j, time in enumerate(times):
            rows['pulses'].append([R, h, int(free), factor, time, total[j],
                                   energy[j]/total[j], var[j]/variance, response[j]])
        print(R, h, free, factor, 'corr', corr, 'energy', energy[[30,60,120]]/total[0],
              flush=True)


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    sol = profile()
    headers = dict(cuts='wall step free radius entropy spacing correlation',
                   local='wall step free variance_density detector_X detector_P',
                   pulses='wall step free squeeze time excess core_fraction variance_ratio impulse')
    rows = {name: [] for name in headers}
    for R in (12, 18):
        for h in (.04, .02, .01):
            for free in (False, True):
                ground(sol, h, R, free, rows)
    for name in rows:
        base.save(out, name, headers[name], rows[name])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
