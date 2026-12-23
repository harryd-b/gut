"""Phase 134. Kinematic controls on marked words, no empirical masses."""
import argparse
import csv
from math import acosh, cosh, exp, hypot, isclose, pi, sinh
from pathlib import Path
import numpy as np
from phase126_shapes import polygon, shapes
from phase131_geometry import plateaus


def length(word, c, z):
    x, y = 1, 0
    for i in reversed(word):
        x, y = c[i]*x + z[i]*y.conjugate(), c[i]*y + z[i]*x.conjugate()
    return 2*acosh(abs(x.real))


def shell(m):
    # Fix the same P+ grid for both candidate laws.
    for x in (0.5, 1, 2, 10, m):
        e, p = (x + m*m/x)/2, (x - m*m/x)/2
        assert isclose(e, hypot(p, m), rel_tol=1e-12)
        for t in (-0.8, 0., 0.8):
            y = exp(t)*x
            eb, pb = (y + m*m/y)/2, (y - m*m/y)/2
            assert isclose(eb, e*cosh(t)+p*sinh(t), abs_tol=1e-10)
            assert isclose(pb, p*cosh(t)+e*sinh(t), abs_tol=1e-10)
            assert isclose(eb*eb-pb*pb, m*m, rel_tol=1e-9)
    assert isclose(e, m) and abs(p) < 1e-12
    # Central difference at rest with two decreasing steps.
    errors = []
    for h in (m*0.02, m*0.01):
        curvature = 2*(hypot(m, h)-m)/h**2
        errors.append(abs(m*curvature-1))
    assert errors[1] < .26*errors[0] and errors[1] < 3e-5
    return 1/curvature


def rows():
    ref = None
    for name, delta in shapes():
        c, _, z, h = polygon(delta)[1]
        form = plateaus(np.angle(z[:4]), np.angle(z[4:]))
        last = 0
        for k in range(1, 5):
            word = [0] if k == 1 else [0]*k + [1] + [4]*(k-1) + [5]
            v = h[word].sum(axis=0)
            assert v.tolist() == [1, 0, 0, 0]
            assert (v @ form).tolist() == [0, 1, 1, 1]
            ell = length(word, c, z)
            assert ell > last
            last = ell
            if ref is None:
                assert name == "O" and k == 1
                ref = ell
            linear = ell/ref
            quadratic = linear**2
            if k > 1:
                assert not isclose(linear, quadratic)
            d1, d2 = (q*q*ell/(2*pi) for q in (1., 2.))
            assert d2 == 4*d1 and isclose(2*pi*d2/4, ell)
            yield [name, k, ell, d1, d2, linear, quadratic,
                   shell(linear), shell(quadratic)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    data = list(rows())
    assert len(data) == 52
    print(len(data), "carriers;", 2*len(data), "imposed mass shells")
    for row in data[:4]:
        print(row[1], *(round(row[i], 6) for i in (2, 5, 6)))
    if args.out:
        with args.out.open("w", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["shape", "k", "length", "D_Q1", "D_Q2", "linear_mass",
                             "quadratic_mass", "linear_inertia_fd", "quadratic_inertia_fd"])
            for name, k, *nums in data:
                writer.writerow([name, k, *[round(x, 9) for x in nums]])


if __name__ == "__main__":
    main()
