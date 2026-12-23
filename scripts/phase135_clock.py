"""Phase 135: period integrals and long-word controls. No physical units."""
import argparse
import csv
from math import asinh, cosh, isclose, pi, sinh
from pathlib import Path

import numpy as np
from phase126_shapes import polygon, shapes
from phase134_mass import length, rows as mass_rows

RADIUS = 0.25
BIAS = 0.10


def collar_integrals():
    # Two positive time densities on unit tangent vectors. The correction
    # is a profile times normal velocity, whose absolute value is <= 1.
    x, weights = np.polynomial.legendre.leggauss(64)
    f = np.cos(pi*x/2)**2/RADIUS
    exact = f*np.sin(pi*x)
    assert BIAS/RADIUS < 1
    return RADIUS*(weights @ f), RADIUS*(weights @ exact)


def controls():
    integral, zero = collar_integrals()
    assert isclose(integral, 1) and abs(zero) < 1e-12
    cases = list(mass_rows())
    for name, delta in shapes():
        c, _, z, h = polygon(delta)[1]
        width = asinh(1/sinh(length([1], c, z)/2))
        assert width > RADIUS
        group = [row for row in cases if row[0] == name]
        assert len(group) == 4
        previous = (0, float("inf"))
        for _, k, L, d, *_ in group:
            w = [0]*k + [1] + [4]*(k-1) + [5]
            assert h[w].sum(0).tolist() == [1, 0, 0, 0]
            assert isclose(length(w, c, z), L)
            # Signed period of the collar form equals I(w,b) = +1.
            forward, reverse = L+BIAS*integral, L-BIAS*integral
            plus, minus = d/forward, d/reverse
            assert plus > previous[0] and minus < previous[1]
            assert isclose((forward+reverse)/2, L)
            assert isclose(d/(L+BIAS*zero), 1/(2*pi))
            previous = plus, minus
            yield [name, k, L, width, L+BIAS*zero, forward, reverse,
                   d/L, plus, minus, d]


def long_words():
    # Check two different limiting orbits x and the same perturbation b.
    c, _, z, h = polygon(np.zeros(4))[1]
    for x in ([0], [0, 0, 1, 4, 5]):
        lx = length(x, c, z)
        inv = [(i+4) % 8 for i in reversed(x)]
        for n in (4, 8, 16, 32):
            one = x*n + [1]
            two = x*n + [1] + inv*(n-1) + [5]
            assert h[one].sum(0).tolist() == [n, 1, 0, 0]
            assert h[two].sum(0).tolist() == [1, 0, 0, 0]
            a, b = length(one, c, z), length(two, c, z)
            err1, err2 = abs(a/n-lx), abs(b/(2*n-1)-lx)
            if n > 4:
                assert err1 < last1 and err2 < last2
            last1, last2 = err1, err2
        print("L(x), single and paired lengths per copy at n=32", lx, a/n, b/63)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    data = list(controls())
    assert len(data) == 52
    print("cases", len(data), "minimum collar width", min(r[3] for r in data))
    long_words()
    if args.out:
        with args.out.open("w", newline="") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(["shape", "k", "length", "collar_width", "exact_form_period",
                          "forward_period", "reverse_period", "canonical_gap",
                          "forward_gap", "reverse_gap", "equal_tick_gap"])
            for name, k, *values in data:
                out.writerow([name, k, *[round(v, 10) for v in values]])


if __name__ == "__main__":
    main()
