"""Marked octagon words, current profiles and an independent geometric check."""
from itertools import combinations
import numpy as np
from phase125_generate import elements

# Fixed orientation, cyclic representatives, in Phase 129 order.
WORDS = ((1, 3, 6), (0, 3, 6), (0, 2, 5), (0, 3, 5),
         (3,), (0,), (2,), (1,), (0, 5), (2, 7), (1, 6), (0, 3))


def plateaus(start, end):
    # Integral f_i df_j. Each ramp lies on a constant part of every other f.
    def inside(z):
        return ((z[None, :] - start[:, None]) % (2*np.pi)
                < ((end - start) % (2*np.pi))[:, None]).astype(int)
    k = inside(start) - inside(end)
    np.fill_diagonal(k, 0)
    assert np.array_equal(k, -k.T)
    return k


def predict(geometry):
    _, _, z, sides = geometry
    counts = np.array([sides[list(w)].sum(0) for w in WORDS])
    angles = np.angle(z)
    form = plateaus(angles[:4], angles[4:])
    return counts, form, counts @ form @ counts.T


def segments(geometry, offset, words=WORDS):
    c, _, z, _ = geometry
    a, b = np.ones(len(words), complex), np.zeros(len(words), complex)
    for j, word in enumerate(words):
        for i in word:
            a[j], b[j] = (c[i]*a[j] + z[i]*b[j].conjugate(),
                          c[i]*b[j] + z[i]*a[j].conjugate())
    a, b = a*np.sign(a.real), b*np.sign(a.real)
    half = np.arccosh(a.real)
    # Midpoint of ideal endpoints in Klein coordinates, then Poincare.
    mid = 1j*a.imag/b.conj()
    foot = mid/(1 + np.sqrt(1 - abs(mid)**2))
    t = half[:, None]*np.array([offset-0.5, offset+0.5])
    f = np.sinh(t)/np.sinh(half[:, None])
    x = np.cosh(t) + 1j*a.imag[:, None]*f
    y = b[:, None]*f
    return (x*foot[:, None]+y)/(y.conj()*foot[:, None]+x.conj()), 2*half


def cross(u, v):
    return (u.conjugate()*v).imag


def geometric(geometry, offset=0.037, words=WORDS, unsigned=False):
    # Count intersections of one period with translated periods, no homology.
    seg, lengths = segments(geometry, offset, words)
    radius = 2*np.arctanh(abs(seg).max())
    # An intersecting translate moves the origin by at most twice radius.
    a, b, _ = elements(8, 2*radius + 1e-6, 1/geometry[1], geometry)
    a, b = np.r_[1, a][:, None, None], np.r_[0, b][:, None, None]
    p = (a*seg+b)/(b.conj()*seg+a.conj())
    k = 2*p/(1+abs(p)**2)
    out = np.zeros((len(seg), len(seg)), int)
    for i, j in combinations(range(len(seg)), 2):
        u = k[0, i, 1]-k[0, i, 0]
        v = k[:, j, 1]-k[:, j, 0]
        delta = k[:, j, 0]-k[0, i, 0]
        det = cross(u, v)
        ok = abs(det) > 1e-11
        t = cross(delta[ok], v[ok])/det[ok]
        s = cross(delta[ok], u)/det[ok]
        margin = np.minimum.reduce([s, t, 1-s, 1-t])
        assert np.all(abs(margin) > 1e-8)
        hits = det[ok][margin > 0]
        out[i, j] = len(hits) if unsigned else np.sign(hits).sum()
    return (out + out.T if unsigned else out - out.T), lengths
