"""Dimensionless geometric checks. Neither trial dynamics is a mass prediction."""
import argparse
import csv
from math import acosh, asinh, ceil, cosh, exp, hypot, isclose, pi, sinh
from pathlib import Path

import numpy as np
from phase134_mass import length, rows as marked_rows
from phase126_shapes import polygon, shapes


def length_check(L, n):
    angle = 2*pi*np.arange(512)/512
    f = np.cos(n*angle)
    df = -(2*pi*n/L)*np.sin(n*angle)
    target = 1+(2*pi*n/L)**2
    errors = []
    for eps in (0.02, 0.01, 0.005):
        speed = np.hypot(np.cosh(eps*f), eps*df)
        quotient = 2*(speed.mean()-1)/(eps**2*np.mean(f*f))
        errors.append(abs(quotient/target-1))
    assert errors[-1] < 1e-4
    assert errors[-1] <= errors[0]/10 + 1e-9
    # Tangential reparametrization of the undeformed circle.
    assert np.isclose(np.mean(abs(1+0.1*np.cos(angle))), 1)
    return errors[-1]


def spectral_check(L):
    # Direct matrix diagonalization, independent of the Fourier formula.
    size = 128
    shift = np.roll(np.eye(size), 1, axis=0)
    lap = (2*np.eye(size)-shift-shift.T)*(size/L)**2
    eig = np.linalg.eigvalsh(lap + np.eye(size))
    want = 1+(2*pi/L)**2
    assert abs(eig[0]-1) < 1e-10
    assert np.allclose(eig[1:3], want, rtol=2.1e-4, atol=0)
    return max(length_check(L, n) for n in (0, 1, 2))


def log_factor(x, m):
    # Log product over the actual discrete cyclic spectrum.
    eig = (x/m)**2 + 4*np.sin(pi*np.arange(m)/m)**2
    val = 0.5*np.log(eig).sum()
    assert isclose(val, np.log(2*sinh(m*asinh(x/(2*m)))), abs_tol=1e-9)
    return val


def orbit_check(L, r):
    x = r*L
    # Integrate the fundamental matrix over one short step and power it.
    # Trace, rather than subtraction of large entries in the determinant.
    step = x/4096
    identity = np.eye(2)
    a = step*np.array([[0., 1.], [1., 0.]])
    rk4 = identity + a + a@a/2 + a@a@a/6 + a@a@a@a/24
    trace = np.trace(np.linalg.matrix_power(rk4, 4096))
    exact = 2*sinh(x/2)
    assert isclose(trace, 2*cosh(x), rel_tol=3e-7)
    assert isclose((trace-2)**0.5, exact, rel_tol=2e-7)
    # Cancel the leading M^-2 bias in log determinant.
    approx = (4*log_factor(x, 4096)-log_factor(x, 2048))/3
    error = abs(exp(approx)/exact-1)
    assert error < 2e-7
    return error


def current(L):
    # The minimizer lies at floor or ceil of L/(2*pi), excluding zero.
    n = np.arange(1, ceil(L/(2*pi))+3)
    k = 2*pi*n/L
    omega = k + 1/k
    j = omega.argmin()
    assert omega[j] >= 2-1e-12
    # On cos/sin coefficients the current pairing is k times a skew block.
    block = np.array([[0., k[j]], [-k[j], 0.]])
    generator = np.linalg.solve(block.T, (1+k[j]**2)*np.eye(2))
    assert np.allclose(abs(np.linalg.eigvals(generator)), omega[j])
    return int(n[j]), omega[j]


def extended():
    """Exploratory follow-up after the four-word test, not a blind sample."""
    for name, delta in shapes():
        c, _, z, h = polygon(delta)[1]
        a = acosh(c[0])
        # Off-diagonal product of b in the eigenbasis of a.
        bc = (z[1]*np.conj(z[0])/abs(z[0])).imag**2
        prev = None
        first = None
        for k in range(1, 61):
            word = [0]*k + [1] + [4]*(k-1) + [5]
            assert h[word].sum(0).tolist() == [1, 0, 0, 0]
            L = length(word, c, z)
            halftrace = (1+bc)*cosh(a) - bc*cosh((2*k-1)*a)
            assert abs(L-2*acosh(abs(halftrace))) < 1e-10
            n, freq = current(L)
            if prev:
                assert L > prev[0]
                if k == 2:
                    assert freq < prev[2]
                if first is None and freq-prev[2] > 1e-10:
                    first = [name, k-1, *prev, k, L, n, freq]
            prev = (L, n, freq)
        assert first is not None
        yield first


def run():
    rows, errors, det_errors = [], [], []
    for shape, word, L, *_ in marked_rows():
        errors.append(spectral_check(L))
        det_errors.extend(orbit_check(L, r) for r in (1, 2, 3))
        mode, omega = current(L)
        rows.append([shape, word, L, 1., hypot(1, 2*pi/L), mode, omega,
                     exp(L), L/(2*sinh(L/2))])
    assert len(rows) == 52
    for shape in sorted(set(row[0] for row in rows)):
        group = [row for row in rows if row[0] == shape]
        assert np.all(np.diff([row[4] for row in group]) < 0)
    print("max relative length check", max(errors))
    print("max relative determinant error", max(det_errors))
    print("monotonic current cases", sum(
        np.all(np.diff([row[6] for row in rows[i:i+4]]) < 0) or
        np.all(np.diff([row[6] for row in rows[i:i+4]]) > 0)
        for i in range(0, len(rows), 4)))
    for row in rows[:4]:
        print(row)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    parser.add_argument("--reversals", type=Path)
    args = parser.parse_args()
    data = run()
    turns = list(extended())
    print("first upward steps ending at", [(r[0], r[5]) for r in turns])
    if args.reversals:
        with args.reversals.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["shape", "k_before", "length_before", "mode_before",
                             "min_before", "k_after", "length_after", "mode_after",
                             "min_after"])
            writer.writerows(turns)
    if args.out:
        with args.out.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["shape", "word", "length", "local_ground",
                             "local_first_nonconstant", "current_mode", "current_min",
                             "unstable_multiplier", "primitive_trace_coefficient"])
            for shape, word, *values in data:
                writer.writerow([shape, word, *[round(v, 10) for v in values]])
