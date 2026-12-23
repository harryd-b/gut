"""Run from the repository root. Optional argument writes the per-shape CSV."""
import csv
from pathlib import Path
import sys
import numpy as np
from phase126_shapes import polygon, shapes
from phase125_generate import basis, generate
from phase131_geometry import geometric, predict, plateaus


def mismatches(a, b):
    return np.count_nonzero(np.triu(a != b, 1))


def controls(g, counts, form, k):
    raw, _ = generate(8, 3.1, geometry=g, raw=True)
    rows = raw["readings"].tolist()
    perm = [rows.index(row)+1 for row in counts.tolist()]
    assert sorted(perm) == list(range(1, 13))
    print("raw rows in Phase 129 order", perm)
    p, o = basis()  # scoring only
    with np.load(Path(__file__).resolve().parents[1]/"data/phase126/geo126long/O.npz") as d:
        r = d["readings"][:12]
        assert np.array_equal(counts @ o.T @ p, r)
        target = r @ d["omega"] @ r.T
    assert mismatches(k, target) == mismatches(k[4:, 4:], target[4:, 4:]) == 0
    x, y = form[:, 0], form[:, 1]
    single = counts @ (np.outer(x, y)-np.outer(y, x)) @ counts.T
    errors = mismatches(k, single), mismatches(k, -k)
    print("drop second pair, reverse orientation errors", errors)
    assert min(errors) > 0
    # Move the second diameter by the third generator, retaining its class.
    c, _, z, _ = g
    ends = z[[1, 5]]/abs(z[1])
    moved = (c[2]*ends+z[2])/(z[2].conjugate()*ends+c[2])
    new = plateaus(np.angle([z[0], moved[0]]), np.angle([z[4], moved[1]]))
    assert form[0, 1] == 1 and new[0, 1] == 0
    # Three disjoint intervals with one interleaved pair of profiles each.
    start = np.array([0, 1, 4, 5, 8, 9])*np.pi/6
    assert np.array_equal(plateaus(start, start+np.pi/3),
                          np.kron(np.eye(3), [[0, 1], [-1, 0]]))


def main():
    rows = []
    for name, d in shapes():
        g = polygon(d)[1]
        counts, form, k = predict(g)
        if name == "O":
            controls(g, counts, form, k)
            reference = k
        assert np.array_equal(reference, k)
        for offset in (0.037, -0.091):
            observed, lengths = geometric(g, offset)
            assert np.array_equal(observed, k), (name, offset, observed-k)
        print(name, lengths.min(), lengths.max())
        matches = 66 - mismatches(observed, k)
        held = 28 - mismatches(observed[4:, 4:], k[4:, 4:])
        rows.append([name, matches, held, *[round(x, 10) for x in lengths]])
    if len(sys.argv) == 2:
        with open(sys.argv[1], "w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["shape", "matches", "held_out_matches"] +
                            [f"length_{i}" for i in range(1, 13)])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
