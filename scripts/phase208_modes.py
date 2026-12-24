"""Physical rotation weights of the vacuum Fourier symbols."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial.transform import Rotation
from phase161 import save


def kernel(M):
    _, s, vh = np.linalg.svd(M, full_matrices=True)
    return vh[np.count_nonzero(s > 1.e-10):].T


def symbols(axis, frequency):
    eta = np.diag([1., -1., -1., -1.])
    k = np.r_[frequency, axis]
    p = eta @ k
    kk = k @ p
    R = np.eye(4)
    R[1:, 1:] = Rotation.from_rotvec(.61*axis).as_matrix()
    basis = []
    for i, e in enumerate(np.eye(4)):
        for f in np.eye(4)[i:]:
            t = np.outer(e, f) + np.outer(f, e)
            basis.append(t / np.linalg.norm(t))
    flat = np.array(basis).reshape(10, 16)

    def coords(h):
        return flat @ h.ravel()

    def ricci(h):
        v = h @ p
        return (kk*h + np.trace(eta @ h)*np.outer(k, k)
                - np.outer(k, v) - np.outer(v, k))/2

    gauge = np.column_stack([coords(np.outer(k,e)+np.outer(e,k)) for e in np.eye(4)])
    yield ('metric', np.column_stack([coords(ricci(h)) for h in basis]),
           gauge, np.column_stack([coords(R @ h @ R.T) for h in basis]), [-2, 2])
    yield 'sigma', kk*np.eye(3), np.zeros((3, 0)), np.eye(3), [0, 0, 0]
    yield 'Maxwell_control', kk*np.eye(4)-np.outer(k,p), k[:, None], R, [-1, 1]


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    rows = []
    for name, axis in [('z', np.array([0.,0.,1.])), ('tilted', np.array([.36,.48,.8]))]:
        for w in (1., 1.25):
            for field, M, G, R, expected in symbols(axis, w):
                assert np.linalg.norm(M @ G) < 1.e-10
                Q = kernel(np.vstack([M, G.T]))
                assert kernel(M).shape[1] == Q.shape[1]+G.shape[1]
                D = Q.T @ R @ Q
                assert np.linalg.norm(R @ Q-Q @ D) < 1.e-10
                weights = np.sort(np.angle(np.linalg.eigvals(D))/.61)
                target = expected if w == 1 else []
                assert len(weights) == len(target) and np.allclose(weights,target,atol=1.e-10,rtol=0)
                rows.append([name,w,field,kernel(M).shape[1],G.shape[1],len(weights),
                             ' '.join(str(round(x)) for x in weights)])
    save(out,'modes','axis frequency field kernel gauge physical weights',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
