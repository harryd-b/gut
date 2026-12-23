"""Closed geodesics in a regular hyperbolic octagon or decagon with opposite sides."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def basis():
    p = np.eye(4, dtype=int)
    p[:2,2:] = [[1,1],[-1,-1]]
    o = np.triu(np.ones((4,4),dtype=int),1)
    return p, o-o.T


def polygon(n):
    assert n in (8,10)
    alpha, beta = np.pi/n, (1 if n == 8 else 2)*np.pi/n
    c = np.cos(beta)/np.sin(alpha)
    r = 1/(np.tan(alpha)*np.tan(beta))
    z = np.sqrt(c*c-1)*np.exp(2j*np.pi*np.arange(n)/n)
    u = np.eye(4,dtype=np.int16)
    if n == 10:
        u = np.vstack([u, [-1,1,-1,1]])
    return c, r, z, np.vstack([u,-u])


def elements(n, limit, extra):
    c, r, z, h = polygon(n)
    maxtrace = np.cosh(limit/2)
    radius = np.sinh(limit/2)*r*extra
    a, b = np.array([1+0j]), np.array([0j])
    v = np.zeros((1,4),dtype=np.int16)
    chunks = []
    visited = 0
    while len(a):
        children = []
        for k, w in enumerate(z):
            # Left multiplication. The nearest inward side determines one parent.
            x = c*a + w*b.conj()
            good = (abs(x) <= np.hypot(1,radius)+1e-7) & (abs(x) > abs(a)+1e-8)
            y = c*b[good] + w*a[good].conj()
            x = x[good]
            angle = np.angle(y*x)*n/(2*np.pi)
            parent = np.floor(angle+0.5+1e-10).astype(int) % n
            ok = parent == k
            if ok.any():
                children.append((x[ok], y[ok], v[good][ok]+h[k]))
        if not children:
            break
        a,b,v = [np.concatenate(col) for col in zip(*children)]
        visited += len(a)
        assert np.min(abs(a.real)) > 1.00001
        ok = abs(a.real) <= maxtrace+1e-8
        sign = np.sign(a.real[ok])
        chunks.append((a[ok]*sign, b[ok]*sign, v[ok]))
    print("centres",visited,flush=True)
    return [np.concatenate(col) for col in zip(*chunks)]


def generate(n, limit, extra=1.0):
    a,b,v = elements(n,limit,extra)
    c, r, z, _ = polygon(n)
    def coords(x,y):
        return np.column_stack([x.real,x.imag,y.real,y.imag])
    tree = cKDTree(coords(a,b))
    near = tree.query(tree.data,k=2)[0][:,1]
    assert near.min() > 1e-5, near.min()
    rows, cols = [], []
    radius = np.sinh(limit/2)*r*extra
    def match(x,y):
        dist, j = tree.query(coords(x,y))
        assert dist.max(initial=0) < 1e-5, (dist.max(),len(j))
        return j
    for w in z:
        x,y = c*a+w*b.conj(), c*b+w*a.conj()
        u,t = c*x-y*w.conjugate(), c*y-x*w
        ok = abs(t) <= radius-1e-7
        j = match(u[ok],t[ok])
        assert np.array_equal(v[j],v[ok])
        rows.append(np.flatnonzero(ok))
        cols.append(j)
    graph = coo_matrix((np.ones(sum(map(len,rows)),dtype=np.int8),
                        (np.concatenate(rows),np.concatenate(cols))),shape=(len(a),len(a)))
    count, group = connected_components(graph,directed=False)
    _, first = np.unique(group,return_index=True)
    inv = group[match(a.conj(),-b)]
    partner = inv[first]
    assert np.array_equal(partner[group],inv)
    assert np.all(partner != np.arange(count))
    assert np.array_equal(partner[partner],np.arange(count))
    assert np.array_equal(v[first],-v[first[partner]])
    # Positive trace powers, each root present whenever its power is in the search ball.
    power = np.zeros(count,dtype=bool)
    x,y = a.copy(),b.copy()
    idx = np.arange(len(a))
    while len(idx):
        x,y = x*a[idx]+y*b[idx].conj(), x*b[idx]+y*a[idx].conj()
        ok = (abs(y) < radius-1e-7) & (x.real < np.cosh(limit/2)+1e-8)
        x,y,idx = x[ok],y[ok],idx[ok]
        if len(idx):
            power[group[match(x,y)]] = True
    assert np.array_equal(power,power[partner])
    use = first[(partner > np.arange(count)) & ~power]
    lengths = 2*np.arccosh(a[use].real)
    order = np.argsort(lengths)
    lengths = lengths[order]
    p,o = basis()
    readings = v[use[order]] @ o.T @ p
    blocks = np.r_[0,np.cumsum(np.diff(lengths)>1e-7)]
    hist = np.bincount(blocks)
    print(n, "primitive",len(use),"first",lengths[0],"counts",hist[:12],flush=True)
    if n == 8 and limit >= 8.3:
        assert np.array_equal(hist[:10],[12,12,24,48,24,24,4,48,24,96])
    assert np.isclose(lengths[0],2*np.arccosh(c),rtol=1e-7) if n==8 else True
    return dict(omega=p.T@o@p, readings=readings, blocks=blocks), lengths


if __name__ == "__main__":
    import sys
    n,limit,out = int(sys.argv[1]),float(sys.argv[2]),sys.argv[3]
    data,lengths = generate(n,limit,float(sys.argv[4]) if len(sys.argv)>4 else 1.)
    np.savez_compressed(out,**data)
