"""Path parity, integral lines and exchange in two candidate field spaces."""
from itertools import product
from pathlib import Path
import csv
import numpy as np
from sympy import Matrix
from phase310 import enumerate_group, catalogue
from phase125_score import reference

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase311'
out.mkdir(parents=True,exist_ok=True)


def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def check(a,b):
    assert np.max(abs(a-b))<1e-8


def canon(x):
    return min(tuple(x),tuple(-x))


def parity(short,group,name,summary,lines):
    n = len(short)
    indices = {canon(x):i for i,x in enumerate(short)}
    assert len(indices)==n
    # In a transitive signed permutation action, any invariant real line
    # has equal absolute entries. Enumerate all sign patterns modulo reversal.
    patterns = np.array([(1,)+p for p in product((-1,1),repeat=n-1)]).T
    for odd in (False,True):
        actions = []
        V = patterns.copy()
        for g in group:
            A = np.zeros((n,n),dtype=int)
            for i,x in enumerate(short):
                y = g@x
                j = indices[canon(y)]
                A[j,i] = -1 if odd and np.array_equal(y,-short[j]) else 1
            assert np.array_equal(A.T@A,np.eye(n))
            if odd:
                assert np.array_equal(short.T@A,g@short.T)
            actions.append(A)
            Y = A@V
            V = V[:,np.all(Y==Y[:1]*V,axis=0)]
        assert all(any(A[j,0] for A in actions) for j in range(n))
        fixed = Matrix(sum(actions)).rank()
        summary.append(dict(surface=name,odd=odd,dimension=n,fixed=fixed,
                            lines=V.shape[1],homologyRank=Matrix(short).rank()))
        for v in V.T:
            signs = [int((A@v)[0]) for A in actions]
            projected = short.T@v if odd else np.zeros(4,dtype=int)
            if odd:
                assert np.all(projected==0)
            lines.append(dict(surface=name,odd=odd,pattern=' '.join(map(str,v)),
                              negativeActions=signs.count(-1),firstPairing=v[0],
                              norm=v@v,residue=1/(v@v)))


def polarity(short,O,name,signs):
    x = short[0]
    y = next(y for y in short if x@O@y==1 or x@O@y==-1)
    for path,charge in product((1,-1),repeat=2):
        z = path*x
        crossing = int(charge*(z@O@y)/(x@O@y))
        even = charge*np.outer(z,z)
        assert crossing==path*charge
        assert np.array_equal(even,charge*np.outer(x,x))
        assert np.array_equal(charge*z,crossing*x)
        signs.append(dict(surface=name,path=path,charge=charge,crossing=crossing,
                          evenSource=int(np.trace(even)//(x@x)),costRatio=charge**2))


def orbit_counts(r,b,group,name,rows):
    # Distinct signed homology classes modulo +/- within each length group.
    total = 0
    for block in np.unique(b):
        remaining = {canon(x) for x in r[b==block]}
        size = len(remaining)
        count = 0
        while remaining:
            x = np.array(next(iter(remaining)))
            orbit = {canon(g@x) for g in group}
            assert orbit<=remaining
            remaining -= orbit
            count += 1
        total += count
        rows.append(dict(surface=name,block=block,classes=size,orbits=count,
                         cumulativeFixed=total))


def response(space,name,u,P,rows):
    n = len(u)
    I = np.eye(n)
    check(P@P,P)
    check(P.T,P)
    check(u@u,1.)
    f = u@P@u
    pair = np.eye(n)[1] if space=='carrier' else None
    if pair is None:
        # A second unit dyad built from an orthogonal geometric vector.
        vals,V = np.linalg.eigh(u.reshape(4,4))
        pair = np.outer(V[:,0],V[:,0]).ravel()
    check(u@pair,0.)
    for a in (.5,1.,2.):
        # Inverse kinetic metric preserving the total strength of each source.
        b = (1-a*f)/(1-f)
        assert b>0
        K = P/a+(I-P)/b
        M = (I-P)/b
        check(np.linalg.solve(K,M),I-P)
        check(u@np.linalg.solve(K,u),1.)
        check(pair@np.linalg.solve(K,pair),1.)
        cross = pair@np.linalg.solve(K,u)
        check(cross,(a-b)*f)
        for t in (.01,.1,1.):
            G = u@np.linalg.solve(t*K+M,u)
            check(G,a*f/t+(1-a*f)/(t+1))
        rows.append(dict(surface=name,space=space,a=a,b=b,total=1,
                         residue=a*f,gapSquared=1,orthogonalCross=cross))


def local_graph(short,O,name,locality):
    # Exploratory extension of the Phase 222 test, now without a fixed uniform scale.
    n = len(short)
    A = abs(short@O@short.T)
    L = np.diag(A.sum(axis=1))-A
    assert Matrix(L).rank()==n-1
    basis = np.zeros((n*(n+1)//2,n,n),dtype=int)
    for X,(i,j) in zip(basis,zip(*np.triu_indices(n))):
        X[i,j] = X[j,i] = 1
    KL = basis@L
    absent = np.triu(A==0,1)
    for k,d in product((False,True),repeat=2):
        eq = [(KL-L@basis).reshape(len(basis),-1)]
        if k:
            eq.append(basis[:,absent])
        if d:
            eq.append(KL[:,absent])
        free = len(basis)-Matrix(np.hstack(eq)).to_DM().rank()
        locality.append(dict(surface=name,kinetic=k,restoring=d,free=free))


def test(name,sides,summary,lines,blocks,tensors,controls,signs,locality):
    with np.load(root/f'data/phase125/{name}max.npz') as data:
        r,b,O = [data[k].astype(int) for k in ('readings','blocks','omega')]
    short = r[b==0]
    group = enumerate_group(short,O)
    base = catalogue(r,b)
    for g in group:
        assert np.array_equal(catalogue(r@g.T,b),base)
    parity(short,group,name,summary,lines)
    polarity(short,O,name,signs)
    local_graph(short,O,name,locality)
    orbit_counts(r,b,group,name,blocks)
    n = len(short)
    response('carrier',name,np.eye(n)[0],np.ones((n,n))/n,controls)
    H = reference(sides)
    C = np.linalg.cholesky(H).T
    # Symmetric tensors encoded in R^16 with the Frobenius inner product.
    trace = np.eye(4).ravel()/2
    P = np.outer(trace,trace)
    reynolds = np.zeros((16,16))
    for g in group:
        A = C@g@np.linalg.inv(C)
        check(A.T@A,np.eye(4))
        U = np.kron(A,A)
        check(U@P@U.T,P)
        reynolds += U/len(group)
    v = short@C.T
    v /= np.linalg.norm(v,axis=1)[:,None]
    data = np.array([np.outer(x,x).ravel() for x in v])
    check(data@trace,np.full(n,.5))
    check(reynolds@data.T,(reynolds@data.T)[:,0:1])
    rank = Matrix([np.outer(x,x).ravel().tolist() for x in short]).rank()
    trace_inside = np.linalg.norm(trace-data.T@np.linalg.lstsq(data.T,trace,rcond=None)[0])<1e-8
    tensors.append(dict(surface=name,rank=rank,traceInSpan=trace_inside,
                        traceWeight=.25,fullFixedWeight=np.linalg.norm(reynolds@data[0])**2))
    response('quadratic',name,data[0],P,controls)


if __name__=='__main__':
    tables = {k:[] for k in ('summary','lines','blocks','tensors','controls','signs','locality')}
    for name,sides in [('A',8),('B',10)]:
        test(name,sides,*tables.values())
    assert [(s['fixed'],s['lines']) for s in tables['summary']]==[(1,1),(0,0),(1,1),(0,1)]
    assert [row['rank'] for row in tables['tensors']]==[10,5]
    for key,rows in tables.items():
        save(key,rows)
        if key!='blocks':
            print(key,rows[:4])
        else:
            print([max(row['cumulativeFixed'] for row in rows if row['surface']==n) for n in 'AB'])
