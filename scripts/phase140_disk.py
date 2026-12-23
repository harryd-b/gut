"""Phase 140. Compare disk quadrature with boundary mode data."""
import argparse
import csv
import numpy as np
from scipy.special import roots_legendre
from phase126_shapes import polygon, shapes


def evaluate(a, b, coeff, boundary, disk, weights):
    # Real part of an analytic polynomial after a disk automorphism.
    def transform(z):
        return (a*z+b)/(b.conjugate()*z+a.conjugate())

    poly = np.polynomial.polynomial
    values = poly.polyval(transform(boundary), coeff).real
    h = np.fft.rfft(values)[1:-1] / len(values)
    k = np.arange(1, len(h)+1)
    fractions = 4*k*abs(h)**2  # energy divided by pi
    derivative = poly.polyval(transform(disk), poly.polyder(coeff))
    derivative *= (abs(a)**2-abs(b)**2)/(b.conjugate()*disk+a.conjugate())**2
    area = weights @ np.mean(abs(derivative)**2, axis=1)
    return area, fractions


def experiment():
    z = np.exp(2j*np.pi*np.arange(4096)/4096)
    nodes, weights = roots_legendre(128)
    r = (nodes+1)/2
    disk = r[:, None]*z[None, ::4]
    profiles = {"first": [0, 1], "mixed": [0, 1, .4j, 0, -.2+.1j]}
    for name, d in shapes():
        c, _, shifts, _ = polygon(d)[1]
        maps = [("rotation", np.exp(.37j), 0)]
        maps.extend((str(i), c[i], shifts[i]) for i in range(4))
        for label, a, b in maps:
            t = abs(b/a)
            for kind, coeff in profiles.items():
                area, f = evaluate(a, b, coeff, z, disk, weights*r)
                expected = np.arange(len(coeff)) @ np.abs(coeff)**2
                k = np.arange(1, len(f)+1)
                error = max(abs(area-expected), abs(f.sum()-expected),
                            abs(area-f.sum()))/expected
                assert error < 1e-8
                if kind == "first":
                    predicted = k*(1-t*t)**2*t**(2*k-2)
                    assert np.sum(abs(f-predicted)) < 1e-9
                    if label != "rotation":
                        assert abs(k @ f - 1) > .1
                if label == "rotation":
                    assert np.allclose(f[:len(coeff)-1],
                                       (np.arange(len(coeff))*np.abs(coeff)**2)[1:],
                                       atol=1e-12, rtol=0)
                yield [name, label, kind, area, f.sum(), error,
                       f[0]/expected, k @ f, int(np.argmax(f))+1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    rows = list(experiment())
    assert len(rows) == 130
    first = [r for r in rows if r[2] == "first" and r[1] != "rotation"]
    print("max relative discrepancy", max(r[5] for r in rows))
    for i in (6, 7, 8):
        print(i, min(r[i] for r in first), max(r[i] for r in first))
    with open(args.out, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["shape", "map", "profile", "area_over_pi",
                         "boundary_over_pi", "relative_error", "first_fraction",
                         "quadratic_weight_over_pi", "peak_k"])
        writer.writerows(rows)
