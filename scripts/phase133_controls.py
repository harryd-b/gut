"""Phase 133. Conditional detector controls, no physical detector assumed."""
import argparse
import csv
from pathlib import Path
import numpy as np
from phase126_shapes import polygon, shapes
from phase131_geometry import geometric, plateaus
from phase132_visibility import witness

ORDERS = (2, 3, 4, 5, 6, 9)
SHORT = {"ac": (0, 2), "aacd": (0, 0, 2, 3), "a/c": (0, 6),
         "a": (0,), "-a": (4,), "w2": (0, 1, 0, 5)}


def inputs():
    geom = polygon(np.zeros(4))[1]
    words = [(1,)] + [w[::-1] for w in SHORT.values()]
    expected = [0, 0, 2, 1, -1, 2]
    for offset in (0.037, -0.091):
        signed, lengths = geometric(geom, offset, words)
        counts, _ = geometric(geom, offset, words, unsigned=True)
        assert signed[1:, 0].tolist() == expected
        assert counts[1:, 0].tolist() == [0, 2, 2, 1, 1, 2]
    assert abs(lengths[-1]-witness(geom, 2)) < 1e-8
    for _, delta in shapes():
        _, _, z, h = polygon(delta)[1]
        form = plateaus(np.angle(z[:4]), np.angle(z[4:]))
        assert [h[list(w)].sum(0) @ form[:, 1] for w in SHORT.values()] == expected
    cases = [(label, k, int(m), length) for label, k, m, length in
             zip(SHORT, expected, counts[1:, 0], lengths[1:])]
    for n in range(3, max(ORDERS)+2):
        w = [0]*(n-1)+[1, 0, 5]
        assert geom[3][w].sum(0).tolist() == [n, 0, 0, 0]
        cases.append((f"w{n}", n, "", witness(geom, n)))
    return cases


def detector(n, cases):
    # Neutral pointer index j inside a fixed charge sector. Move the whole
    # experiment by rho^(it), where rho is proportional to diag(exp(-j)).
    j = np.arange(n)
    basis = np.eye(n, dtype=complex)
    u = np.roll(basis, 1, axis=0)
    assert np.array_equal(np.linalg.matrix_power(u, n), basis)
    for t in (0., 0.37, -1.2):
        transport = np.exp(-1j*t*j)
        moved = transport[:, None]*u*transport.conj()[None, :]
        for label, k, m, length in cases:
            r = k % n
            psi = np.linalg.matrix_power(moved, k) @ basis[0]
            assert np.allclose(abs(psi)**2, basis[r])
            assert np.allclose(psi, transport*basis[r])
            if n % 2 == 0:
                parity = k % 2
                prob = np.sum(abs(psi[j % 2 == parity])**2)
                squared = np.linalg.matrix_power(moved, k*n//2) @ basis[0]
                assert np.isclose(prob, 1)
                assert np.allclose(abs(squared)**2, basis[parity*n//2])
            if t == 0:
                yield [label, k, m, round(length, 8), round(length/(2*np.pi), 8),
                       n, r, k % 2 if n % 2 == 0 else "", int(n > 2)]
    assert {k % n for _, k, _, _ in cases} == set(range(n))
    for k in (0, 1):
        assert np.allclose(np.linalg.matrix_power(u, k+n), np.linalg.matrix_power(u, k))
    # Full measurement followed by grouping destroys within-bin coherence.
    if n == 4:
        psi = (basis[0]+basis[2])/np.sqrt(2)
        state = np.outer(psi, psi.conj())
        even = np.diag([1, 0, 1, 0])
        direct = even @ state @ even
        grouped = np.diag(np.diag(direct))
        assert np.isclose(np.trace(direct), np.trace(grouped))
        assert np.isclose(direct[0, 2], .5) and grouped[0, 2] == 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    cases = inputs()
    rows = [row for n in ORDERS for row in detector(n, cases)]
    # An irrational phase in turns. Distinct quadrature laws but overlapping
    # one-sample supports. The proof for all integers is in the report.
    k = np.unique([x[1] for x in cases])
    phase = np.exp(2j*np.pi*np.sqrt(2)*k)
    laws = (1+np.column_stack((phase.real, phase.imag)))/2
    assert len(np.unique(laws.round(10), axis=0)) == len(k)
    assert np.all((laws[k != 0] > 0) & (laws[k != 0] < 1))
    print(len(rows), "finite controls;", len(k), "irrational laws")
    if args.out:
        with args.out.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["word", "K", "unsigned_if_counted", "length", "E1_per_Q2",
                        "N", "record", "parity_if_defined", "separates_plus_minus_one"])
            w.writerows(rows)


if __name__ == "__main__":
    main()
