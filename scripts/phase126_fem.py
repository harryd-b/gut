"""Independent Dirichlet energy estimates with paired periodic boundary jumps."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from phase126_shapes import polygon, shapes
from phase125_generate import basis
from phase125_estimate import compatible


def mesh(vertices, depth):
    z = np.r_[vertices,0j]
    boundary = np.arange(8)
    f = np.column_stack((boundary,np.roll(boundary,-1),np.full(8,8)))
    for _ in range(depth):
        n = len(z)
        def encode(a,b):
            return np.minimum(a,b)*n+np.maximum(a,b)
        keys, ids = np.unique(encode(f,np.roll(f,-1,axis=1)),return_inverse=True)
        a,b = z[keys//n],z[keys%n]
        u = (b-a)/(1-a.conj()*b)
        mid = u/(1+np.sqrt(1-abs(u)**2))
        z = np.r_[z,(mid+a)/(1+a.conj()*mid)]
        ab,bc,ca = (ids.reshape(f.shape)+n).T
        a,b,c = f.T
        f = np.vstack([np.c_[a,ab,ca],np.c_[b,bc,ab],np.c_[c,ca,bc],np.c_[ab,bc,ca]])
        edge = encode(boundary,np.roll(boundary,-1))
        boundary = np.c_[boundary,n+np.searchsorted(keys,edge)].ravel()
    return z,f,boundary.reshape(8,-1)


def solve(vertices, depth, return_values=False):
    z,f,edge = mesh(vertices,depth)
    u = z[f]
    v = np.roll(u,-1,axis=1)
    sq = (2*np.arcsinh(abs(u-v)/np.sqrt((1-abs(u)**2)*(1-abs(v)**2))))**2
    # Euclidean comparison triangles using intrinsic edge lengths.
    area4 = np.sqrt(sq.sum(axis=1)**2-2*(sq**2).sum(axis=1))
    w = (sq.sum(axis=1)[:,None]-2*sq)/(2*area4[:,None])
    i,j = f.ravel(),np.roll(f,-1,axis=1).ravel()
    n = len(z)
    a = coo_matrix((w.ravel(),(i,j)),shape=(n,n)).tocsr()
    a = a+a.T
    a.setdiag(-np.asarray(a.sum(axis=1)).ravel())
    a = -a
    jump = np.zeros((n,4))
    eq = np.arange(n)
    eq[:8] = 0
    # u_j - u_(j+5) is the period across side j at the vertices.
    h = np.vstack([np.eye(4),-np.eye(4)])
    for k in range(8):
        j = (5*k)%8
        jump[(j+5)%8] = jump[j]-h[j]
    assert np.allclose(jump[:8]-np.roll(jump[:8],-5,axis=0),h)
    for j in range(4):
        eq[edge[j,1:]] = edge[j+4,:0:-1]
        jump[edge[j,1:]] = h[j]
    ids = np.unique(eq,return_inverse=True)[1]
    P = coo_matrix((np.ones(n),(np.arange(n),ids))).tocsr()[:,1:]
    x = spsolve((P.T@a@P).tocsc(),-P.T@(a@jump))
    values = (jump+P@x) @ np.linalg.inv(basis()[0].T)
    g = values.T@(a@values)
    if return_values:
        return values, g
    om = basis()[0].T@basis()[1]@basis()[0]
    return g, compatible(g,om)


if __name__ == "__main__":
    import sys
    from phase125_score import reference
    out = {}
    for name,d in shapes():
        v = polygon(d)[0]
        levels = [solve(v,k) for k in (4,5,6)]
        raw,g = levels[-1]
        def rel(t):
            return np.linalg.norm(t-g)/np.linalg.norm(g)
        print(name,"raw/proj",rel(raw),"4,5 vs 6",rel(levels[0][1]),rel(levels[1][1]),
              "vs Bolza",rel(reference(8)),flush=True)
        out[name] = g
        out[name+"_raw"] = raw
    np.savez(sys.argv[1],**out)
