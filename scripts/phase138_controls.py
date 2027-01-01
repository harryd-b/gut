"""Phase 138. Numerical samples of the continuous-interval comparison."""
import argparse
import csv
from math import asinh, pi, sinh

import numpy as np
from scipy.signal import correlate
from scipy.special import ndtr
from phase126_shapes import polygon, shapes
from phase131_geometry import plateaus
from phase134_mass import length


def geometry():
    u = [0, 0, 1, 4, 1, 1]
    v = u[::-1]
    assert not any(u == v[i:]+v[:i] for i in range(len(v)))
    for name, delta in shapes():
        c, _, z, h = polygon(delta)[1]
        assert np.array_equal(h[u].sum(0), [1, 3, 0, 0])
        assert np.array_equal(h[u].sum(0), h[v].sum(0))
        assert abs(length(u, c, z)-length(v, c, z)) < 1e-10
        if name == "O":
            form = plateaus(np.angle(z[:4]), np.angle(z[4:]))
            assert form[0, 1] == 1 and np.all(form[2, :2] == -1)
            L = length([2], c, z)
            lower = 8*asinh(1/sinh(L/2))
            assert lower > L
            print("simple c and twist lower bound", L, lower)
            lengths = [length(w, c, z) for w in
                       ([0], [0, 0, 1, 4, 5], [0, 0, 0, 1, 4, 4, 5])]
            print("tied words", length(u, c, z), length(v, c, z))
    return lengths


def ramp(y, profile, offset):
    x = y-offset
    if profile == "A" or profile == "identical":
        return ndtr(x)
    if profile == "B":
        return 0.5*(ndtr((x-1)/0.6)+ndtr((x+0.3)/0.7))
    if profile == "neutral":
        return ndtr(x)-ndtr(x-2)
    if profile == "double":
        return 2*ndtr(x)
    raise ValueError(profile)


def norm2(total, profile, offset, dx):
    # Full-line H^(1/2) norm after x=exp(y), zero on x<0.
    y = np.arange(-total-16, 16, dx)
    f = ramp(y, profile, offset)-ramp(y+total, profile, offset)
    corr = correlate(f, f, mode="full", method="fft")[len(y)-1:]*dx
    j = np.arange(1, min(len(y), int(40/dx)))
    # Integrate positive displacements, adding the half-weight at zero.
    values = 2*(corr[0]-corr[j])/(4*np.sinh(j*dx/2)**2)
    at_zero = np.sum(np.gradient(f, dx)**2)*dx
    same = 2*dx*(values.sum()+0.5*at_zero)
    opposite = 2*corr[0]
    return (same+opposite)/(4*pi)


def sample(L, profile, offset, dx):
    # Secant slope cancels a profile-dependent additive constant.
    values = [norm2(n*L, profile, offset, dx) for n in (1, 8, 16)]
    return values[0], (values[2]-values[1])/8


def cocycle_check(L, profile):
    # Test both scalar and Weyl components of c'(L) at two flow times.
    y = np.arange(-L-16, 16, 0.005)
    def p(shift):
        return ramp(y+shift, profile, 0)

    def B(f, g):
        return np.sum(f*np.gradient(g))

    def k(s):
        return p(-s)-p(0)

    def d(s):
        return p(-s)-p(L-s)

    def phase(s):
        return B(k(s), d(s)) + B(d(0), d(s))/2

    s, t = 0.43, 0.81
    z = d(0)-d(s)
    translated = d(s)-d(s+t)
    assert np.allclose(z+translated, d(0)-d(s+t))
    combined = phase(s)+phase(t)-B(k(s), translated)-B(z, translated)/2
    assert abs(phase(s+t)-combined) < 1e-10
    return phase(s)


def run():
    a, b, c = geometry()
    rows = []
    for profile, q in (("A", 1), ("identical", 1), ("B", 1),
                       ("neutral", 0), ("double", 2)):
        for step, L in (("A", a), ("B", b), ("common", 2*pi),
                        ("A_squared", 2*a), ("held_out", c)):
            target = q*q*L/(2*pi)
            first, slope = sample(L, profile, 0, 0.02)
            fine, refined = sample(L, profile, 0, 0.01)
            shifted, moved = sample(L, profile, 0.731, 0.01)
            assert abs(first-fine) < 2e-5
            assert abs(shifted-fine) < 1e-8
            assert max(abs(x-target) for x in (slope, refined, moved)) < 1e-7
            rows.append([profile, step, L, fine, refined, moved, target,
                         cocycle_check(L, profile)])
    assert all(x[2:] == y[2:] for x, y in zip(rows[:5], rows[5:10]))
    assert abs(rows[0][3]-rows[10][3]) > 1e-3
    print("maximum slope error", max(abs(row[4]-row[6]) for row in rows))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out")
    args = parser.parse_args()
    rows = run()
    if args.out:
        with open(args.out, "w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["profile", "step", "length", "first_norm_squared",
                             "slope", "shifted_slope", "E1", "relative_phase_s043"])
            for name, step, *values in rows:
                writer.writerow([name, step, *[round(x, 10) for x in values]])
