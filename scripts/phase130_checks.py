"""Phase 130. Exact pairing tests and a finite readout control."""
from itertools import combinations, product
from collections import Counter
from pathlib import Path
import numpy as np


def check_pairings():
    root = Path(__file__).resolve().parents[1]
    with np.load(root / "data/phase126/geo126long/O.npz") as data:
        omega = data["omega"]
        v = data["readings"][:12] @ omega  # phase129_phase.py
    k = v @ omega @ v.T
    assert np.issubdtype(k.dtype, np.integer)
    assert np.array_equal(k, sum(np.outer(x, y) - np.outer(y, x)
                                 for x, y in (v.T[:2], v.T[2:])))
    cycles = Counter(int(k[i, j] + k[j, h] + k[h, i])
                     for i, j, h in combinations(range(12), 3))
    print("E7 triangle counts", sorted(cycles.items()))
    assert k[0, 1] + k[1, 2] + k[2, 0] == -1
    upper = np.triu(np.ones((4, 4), dtype=int), 1)
    n = np.array([0, 1, 2, 0])
    control = n[:, None] - n
    for name, a, expected in [("E6", upper - upper.T, 0),
                              ("E7", k[:4, :4], 0), ("control", control, 1)]:
        pf = a[0, 1]*a[2, 3] - a[0, 2]*a[1, 3] + a[0, 3]*a[1, 2]
        fits = 0
        for tail in product(range(3), repeat=3):
            w = np.array((0, *tail))
            fits += int(np.array_equal((w[:, None] - w) % 3, a % 3))
        print(name, "Pfaffian", pf, "ternary fits", fits)
        assert fits == expected and abs(pf) == 1 - expected


def check_readout():
    phase = np.exp(2j*np.pi/3)
    u = np.diag(phase**np.arange(3))
    v = np.roll(np.eye(3), 1, axis=0)
    psi = np.array([1, 1j, 2])/np.sqrt(6)
    rho = np.outer(psi, psi.conj())
    uv, vu = u @ v, v @ u
    assert np.allclose(uv @ rho @ uv.conj().T, vu @ rho @ vu.conj().T)

    def read(state):
        adj = v.conj().T
        return (np.vdot(state, (v + adj) @ state).real/2
                + 1j*np.vdot(state, (v - adj) @ state).imag/2)

    assert abs(read(psi)) > 0.1
    ratio = read(u.conj().T @ psi)/read(psi)
    assert np.isclose(ratio, phase)
    assert read(np.eye(3)[0]) == 0
    print("quadrature ratio", ratio)


if __name__ == "__main__":
    check_pairings()
    check_readout()
