"""Phase 139. Fixed boundary readout on simulated unknown steps."""
import argparse
import csv
from itertools import combinations
from random import Random

from mpmath import mp
from phase126_shapes import shapes, polygon
from phase134_mass import length


def act(h, x):
    return (h[0, 0]*x + h[0, 1]) / (h[1, 0]*x + h[1, 1])


def frame(points):
    x, y, z = points
    s = (z-y)/(x-y)
    return mp.matrix([[s*x, (1-s)*y], [s, 1-s]])


def decode(xs, ys):
    if len(set(xs)) != 3 or len(set(ys)) != 3:
        return "collision"
    h = frame(ys) * frame(xs)**-1
    t = (h[0, 0]+h[1, 1])**2 / (4*mp.det(h))
    if abs(t.imag) > mp.mpf("1e-25") or t.real <= 1:
        return "invalid"
    return 2*mp.acosh(mp.sqrt(t.real))


def two_batches(w, v):
    def radius(z):
        return abs(z)/mp.sqrt(1-abs(z)**2)
    return 2*mp.acosh(radius(v)/(2*radius(w)))


def rounded(points, bits):
    step = 2*mp.pi / 2**bits
    return [mp.expj(step*mp.nint(mp.arg(z)/step)) for z in points]


def disk(a, b):
    return mp.matrix([[a, b], [b.conjugate(), a.conjugate()]])


def rows():
    rng = Random(139)
    u = [0, 0, 1, 4, 1, 1]
    words = {"k1": [0], "u": u, "v": u[::-1]}
    for k in range(2, 5):
        words[f"k{k}"] = [0]*k + [1] + [4]*(k-1) + [5]
    change = disk(mp.sqrt(2), 1)
    for name, d in shapes():
        c, _, z, _ = polygon(d)[1]
        # Remove double-precision determinant drift before taking powers.
        gens = []
        for a, b in zip(c, z):
            h = disk(mp.mpf(float(a)), mp.mpc(complex(b)))
            gens.append(h/mp.sqrt(mp.det(h).real))
        means, lengths = {}, {}
        for label, word in words.items():
            g = mp.eye(2)
            for i in word:
                g = g*gens[i]
            ref = length(word, c, z)
            lengths[label] = ref
            means[label] = act(g, 0)
            xs = [mp.expj(2*mp.pi*rng.random()) for _ in range(3)]
            errors = []
            for h, target in [(g, ref), (g**-1, ref), (g*g, 2*ref),
                              (change*g*change**-1, ref)]:
                ys = [act(h, x) for x in xs]
                errors.append(abs(decode(xs, ys)-target))
                w = act(h, 0)
                errors.append(abs(two_batches(w, act(h, w))-target))
            assert max(errors) < 1e-8
            ys = [act(g, x) for x in xs]
            row = [name, label, ref, float(max(errors))]
            for bits in (16, 24, 32, 48):
                result = decode(rounded(xs, bits), rounded(ys, bits))
                row.append(result if isinstance(result, str) else float(abs(result-ref)))
            yield row
        assert abs(lengths["u"]-lengths["v"]) < 1e-10
        assert min(abs(a-b) for a, b in combinations(means.values(), 2)) > 1e-25
        print(name, "tie mean separation", float(abs(means["u"]-means["v"])))


def controls():
    g = disk(2, mp.sqrt(3))
    h = g*disk(mp.expj(mp.pi/4), 0)
    assert abs(act(g, 0)-act(h, 0)) < 1e-50
    xs = list(map(mp.mpc, [1, 1j, -1]))
    for matrix, half in [(g, 2), (h, mp.sqrt(2))]:
        observed = decode(xs, [act(matrix, x) for x in xs])
        assert abs(observed-2*mp.acosh(half)) < 1e-45
    assert decode(xs, xs) == "invalid"
    assert decode(xs, [1, 1, -1]) == "collision"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    mp.dps = 90
    controls()
    data = list(rows())
    assert len(data) == 78
    print("max ideal error", max(r[3] for r in data))
    for i in range(4, 8):
        values = [r[i] for r in data]
        print((16, 24, 32, 48)[i-4], "bits", "collisions", values.count("collision"),
              "invalid", values.count("invalid"), "within .01",
              sum(isinstance(v, float) and v <= .01 for v in values))
    with open(args.out, "w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["shape", "word", "length", "max_ideal_error",
                         "error16", "error24", "error32", "error48"])
        writer.writerows(data)
