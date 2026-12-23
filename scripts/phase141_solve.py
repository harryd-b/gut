"""Scalar periodic FEM. Run with OPENBLAS_NUM_THREADS=1 and python -B."""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from phase126_shapes import shapes, polygon
from phase126_fem import mesh


def system(d, depth):
    vertices, (c, _, b, _) = polygon(d)
    z, f, edge = mesh(vertices, depth)
    eq = np.arange(len(z))
    eq[:8] = 0
    seam = 0
    for j in range(4):
        eq[edge[j, 1:]] = edge[j+4, :0:-1]
        u = z[np.r_[edge[j+4], (j+5)%8][::-1]]
        mapped = (c[j]*u+b[j])/(b[j].conjugate()*u+c[j])
        seam = max(seam, max(abs(mapped-z[np.r_[edge[j], j+1]])))
    assert seam < 1e-10
    rep, ids = np.unique(eq, return_inverse=True)
    n = len(rep)
    face = ids[f]
    i, j = face.ravel(), np.roll(face, -1, axis=1).ravel()
    keys, counts = np.unique(np.minimum(i,j)*n+np.maximum(i,j), return_counts=True)
    assert n-len(keys)+len(f) == -2 and np.all(counts == 2)
    u = z[f]
    v = np.roll(u, -1, axis=1)
    sq = (2*np.arcsinh(abs(u-v)/np.sqrt((1-abs(u)**2)*(1-abs(v)**2))))**2
    area4 = np.sqrt(sq.sum(axis=1)**2-2*(sq**2).sum(axis=1))
    assert area4.min() > 0
    w = (sq.sum(axis=1)[:, None]-2*sq)/(2*area4[:, None])

    def assemble(x):
        a = coo_matrix((x, (i, j)), shape=(n, n)).tocsr()
        return a+a.T

    a = assemble(w.ravel())
    K = diags(np.asarray(a.sum(1)).ravel())-a
    m = assemble(np.repeat(area4/48, 3))
    M = m+diags(np.asarray(m.sum(1)).ravel())
    from scipy.spatial import cKDTree
    dist, ix = cKDTree(np.c_[z.real,z.imag]).query(np.c_[-z[rep].real,-z[rep].imag])
    half = ids[ix]
    assert max(dist)<1e-10 and np.array_equal(half[half], np.arange(n))
    for mat in (K,M):
        assert abs(mat[half][:,half]-mat).max() < 1e-9*abs(mat).max()
    return K, M, half, z, f, ids, seam


def solve(K, M, half, count=20):
    val, vec = eigsh(K, k=count+1, M=M, sigma=-.1, tol=1e-12,
                     v0=np.random.default_rng(141).normal(size=K.shape[0]), ncv=60)
    a,b = K@vec, M@vec
    norm = lambda x: np.linalg.norm(x,axis=0)
    residual = max(norm(a-b*val)/(norm(a)+(1+abs(val))*norm(b)))
    orth = abs(vec.T@b-np.eye(len(val))).max()
    assert abs(val[0])<1e-8 and val[1]>1e-8 and max(residual,orth)<1e-8, (residual,orth)
    return val, vec, np.sum(vec[half]*b,axis=0), residual, orth


def run(folder, names, depths):
    folder.mkdir(exist_ok=True, parents=True)
    for name,d in shapes():
        if name not in names and 'all' not in names:
            continue
        for depth in depths:
            K,M,half,z,f,ids,seam = system(d, depth)
            for lump in ([False,True] if depth>=6 else [False]):
                mass = diags(np.asarray(M.sum(1)).ravel()).tocsr() if lump else M
                val, vec, parity, res, orth = solve(K,mass,half)
                tag = name+str(depth)+('L' if lump else '')
                print(tag, 'area',round(M.sum(),6),val[1:4], 'res',res,flush=True)
                np.savez(folder/(tag+'.npz'), val=val, vec=vec[:,1:17], parity=parity,
                         checks=[M.sum(),seam,res,orth])


if __name__ == '__main__':
    run(Path(sys.argv[1]),sys.argv[3:],list(map(int,sys.argv[2])))
