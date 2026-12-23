"""Controlled algebra tests for Phase 124. Requires NumPy. No geodesic sampling."""
from math import asinh, acosh, pi, sinh, sqrt
from statistics import NormalDist
import numpy as np


def recover(form, medians):
    """Input symmetric matrix: diagonal for p_i, off diagonal for p_i+p_j."""
    d = len(form)
    if d % 2 or d < 4 or not np.array_equal(form, -form.T):
        raise ValueError("expected a surface intersection form")
    if not np.allclose(form, np.round(form)) or not np.isclose(abs(np.linalg.det(form)), 1):
        raise ValueError("probes must span the integral lattice")
    area = 4*pi*(d//2 - 1)
    norms = area*medians**2/(2*NormalDist().inv_cdf(.75)**2)
    diag = np.diag(norms)
    G = (norms - diag[:, None] - diag[None, :])/2
    np.fill_diagonal(G, diag)
    B = -np.linalg.inv(form)
    J = np.linalg.solve(B, G)
    return G, J


def main():
    eye = np.eye(2)
    zero = np.zeros((2, 2))
    omega = np.block([[zero, eye], [-eye, zero]])
    # Synthetic positive symplectic Gram matrix, in a non-symplectic integral basis.
    shear = np.array([[0.25, 0.4], [0.4, -0.5]])
    S = np.block([[eye, shear], [zero, eye]])
    U = np.eye(4)
    U[0, 1] = 1
    form = U.T @ omega @ U
    v = np.array([2, -1, 5, 3])
    readings = U.T @ omega @ v
    np.testing.assert_allclose(U @ np.linalg.solve(form, readings), v)
    T = S @ np.linalg.inv(U.T)
    medians = np.empty((4, 4))
    for i in range(4):
        for j in range(4):
            w = T[:, i] if i == j else T[:, i] + T[:, j]
            medians[i, j] = NormalDist(0, np.linalg.norm(w)/sqrt(2*pi)).inv_cdf(.75)
    G, J = recover(form, medians)
    np.testing.assert_allclose(G, T.T @ T, atol=1e-12)
    np.testing.assert_allclose(J @ J, -np.eye(4), atol=1e-12)
    print("Synthetic Hodge reconstruction max error:", np.max(abs(G-T.T@T)))
    try:
        recover(2*form, medians)
    except ValueError:
        print("Non-unimodular probes rejected")
    else:
        raise AssertionError("incorrect probe acceptance")
    # A factor-of-two error in the assumed number of carriers affects finite
    # log counts, not the limit. A wrong median calibration changes J itself.
    _, wrong = recover(form, medians*1.1)
    assert np.linalg.norm(wrong @ wrong + np.eye(4)) > 0.1
    for L in (1, 5, 10, 20):
        eps = min(L/2, asinh(1/sinh(L/2)))
        assert eps < L and sinh(eps/2)*sinh(L/2) < 1
        print(f"Cutoff length {L}: hidden twist possible at cuff {eps:.8g}")
    print("Bolza minimum D/Q²:", acosh(1+sqrt(2))/pi)


if __name__ == "__main__":
    main()
