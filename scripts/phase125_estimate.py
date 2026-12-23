"""Phase 125 estimator. Inputs are ordered carrier/probe intersections and probe form."""
import numpy as np
from statistics import NormalDist


def power(a, exponent):
    w, u = np.linalg.eigh((a+a.T)/2)
    if min(w) <= 1e-10:
        raise ValueError("non-positive or degenerate")
    return (u * w**exponent) @ u.T


def compatible(g, b):
    # Congruence to a Euclidean frame, take the absolute value of the skew form.
    s = power(g, .5)
    t = power(g, -.5)
    a = t @ b @ t
    return s @ power(-a @ a, .5) @ s


def estimate(omega, readings, blocks):
    """One complete prefix. Blocks are ordinal tie identifiers, contiguous and sorted."""
    n, d = readings.shape
    assert n > 1 and len(blocks) == n and np.all(np.diff(blocks) >= 0)
    assert omega.shape == (d,d) and np.array_equal(omega, -omega.T)
    assert np.isclose(np.linalg.det(omega), 1)
    x = readings @ np.linalg.inv(omega).T
    factor = 2*np.pi*(d//2-1)/np.log(n)
    z = NormalDist().inv_cdf(.75)
    diag = (np.median(abs(x), axis=0)/z)**2
    med = np.diag(diag)
    for i in range(d):
        for j in range(i):
            q = (np.median(abs(x[:,i]+x[:,j]))/z)**2
            med[i,j] = med[j,i] = (q-diag[i]-diag[j])/2
    estimates = dict(median=factor*med, moment=factor*(x.T @ x)/n)
    try:
        estimates["projected"] = compatible(estimates["moment"], -np.linalg.inv(omega))
    except ValueError:
        pass
    return estimates


if __name__ == "__main__":
    import sys
    data = np.load(sys.argv[1], allow_pickle=False)
    assert set(data.files) == {"omega", "readings", "blocks"}
    np.savez(sys.argv[2], **estimate(**data))
