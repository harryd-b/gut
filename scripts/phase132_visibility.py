"""Arithmetic visibility. Run with --extend to regenerate the longer catalogue."""
import csv
from itertools import combinations
from math import gcd
from pathlib import Path
import argparse
import numpy as np
from phase127_shared import datasets, canonical
from phase125_generate import generate
from phase126_shapes import shapes, polygon
from phase131_geometry import predict
from phase128_blind import inverse

MODULI = range(2, 13)


def visibility(name, r):
    d = np.gcd.reduce(abs(r), axis=1)
    for n in MODULI:
        mask = (r % n == 0).all(axis=1)
        assert np.array_equal(mask, d % n == 0)
        yield [name, len(r), n, int(sum(d == 0)), int(sum(mask & (d > 0))),
               len(set(map(tuple, r[:12] % n)))]


def check(r, omega):
    k = r[:12] @ omega @ r[:12].T
    a = inverse(k[:4, :4])
    assert all(x.denominator == 1 for x in a.flat)
    for n in MODULI:
        inv = a.astype(int) % n
        assert np.array_equal((k[:4, :4] @ inv) % n, np.eye(4))
        for i, j in combinations(range(4, 12), 2):
            b, c = k[:4, i] % n, k[:4, j] % n
            assert (-b @ inv @ c) % n == k[i, j] % n
        for m in range(2, n):
            if n % m == 0:
                pairs = {(x % m, x % (n//m)) for x in range(n)}
                assert (len(pairs) == n) == (gcd(m, n//m) == 1)
        for g in (1, 2, 3, 4):
            j = np.kron(np.eye(g, dtype=int), [[0, 1], [-1, 0]])
            assert np.array_equal((-j @ j) % n, np.eye(2*g))
    print("28 predictions per modulus, factor and genus checks passed")


def witness(geometry, n):
    # a^(n-1) b a b^-1 in left-to-right matrix product convention.
    c, _, z, h = geometry
    word = [0]*(n-1) + [1, 0, 5]
    x, y = 1, 0
    for i in reversed(word):
        x, y = c[i]*x+z[i]*y.conjugate(), c[i]*y+z[i]*x.conjugate()
    assert np.array_equal(h[word].sum(axis=0), [n, 0, 0, 0])
    assert abs(x.real) > 1
    return 2*np.arccosh(abs(x.real))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--extend", action="store_true")
    parser.add_argument("--cache", type=Path, help="use existing 12.7 catalogue")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    rows = []
    for name, r, _, omega in datasets():
        rows.extend(visibility(name, r))
        if name == "O":
            regular = r
            check(r, omega)
    if args.cache or args.extend:
        if args.cache:
            with np.load(args.cache) as d:
                data, lengths = d["readings"], d["lengths"]
        else:
            d, lengths = generate(8, 12.7)
            data = d["readings"]
        assert sorted(map(canonical, data[lengths <= 12+1e-7])) == sorted(map(canonical, regular))
        rows.extend(visibility("O12.7", data.astype(int)))
    for name, delta in shapes():
        geom = polygon(delta)[1]
        v, _, k = predict(geom)
        if name == "O":
            base = v, k
            print("regular witness lengths", [(n, round(witness(geom, n), 5)) for n in MODULI])
        assert np.array_equal(base[0], v) and np.array_equal(base[1], k)
        for n in MODULI:
            assert witness(geom, n) > 0
            assert len(set(map(tuple, v % n))) == 12
    for row in rows:
        if row[0] in ("O", "O12.7", "D") and row[2] <= 5:
            print(row)
    if args.out:
        with args.out.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["shape", "rows", "modulus", "zero", "additional_invisible",
                        "distinct_first_12_in_saved_order"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
