"""Symmetry and marked-source tests on the Phase 125 integral catalogue."""
import csv
from itertools import combinations, product
from pathlib import Path
import numpy as np
from sympy import Matrix
from phase125_score import reference

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase310'
out.mkdir(parents=True,exist_ok=True)
I = np.eye(4,dtype=int)


def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def catalogue(r,b):
    # Both orientations, including multiplicity within every length block.
    a = np.column_stack((np.tile(b,2),np.vstack([r,-r])))
    return a[np.lexsort(a.T[::-1])]


def enumerate_group(r,O):
    U = next(r[list(c)].T for c in combinations(range(len(r)),4)
             if abs(Matrix(r[list(c)]).det())==1)
    inverse = np.array(Matrix(U).inv()).astype(int)
    target = U.T@O@U
    choices = np.vstack([r,-r])
    ordered = catalogue(r,np.zeros(len(r),int))

    def extend(cols):
        i = len(cols)
        if i==4:
            g = np.array(cols).T@inverse
            if np.array_equal(catalogue(r@g.T,np.zeros(len(r),int)),ordered):
                assert np.array_equal(g.T@O@g,O)
                yield g
            return
        for y in choices:
            if all(x@O@y==target[j,i] for j,x in enumerate(cols)):
                yield from extend(cols+[y])

    group = list(extend([]))
    keys = {tuple(g.flat) for g in group}
    assert len(keys)==len(group) and all(tuple((a@b).flat) in keys for a in group for b in group)
    return group


def dimensions(group):
    # Reynolds projections on invariant covectors, bilinears and symmetric forms.
    cols = []
    for i,j in product(range(4),repeat=2):
        X = np.outer(I[i],I[j])
        cols.append(sum(g.T@X@g for g in group).ravel())
    linear = np.array(cols).T
    sym = np.array([linear[:,4*i+j]+linear[:,4*j+i]
                    for i in range(4) for j in range(i,4)])
    rank = lambda a: Matrix(a).to_DM().rank()
    return dict(fixed=rank(sum(group)),bilinear=rank(linear),metrics=rank(sym))


def check(A,B):
    assert np.max(np.abs(A-B))<1e-8


def axis_tests(x,q,O,D,K,marked,axes):
    h, = [g for g in marked if np.array_equal(g@x,x) and not np.array_equal(g,I)]
    assert np.array_equal(h@h,I)
    check(h.T@q,q)
    y = O@D@x
    pair = np.column_stack([x,y])
    assert Matrix(h-I).rank()==2 and np.array_equal(h@pair,pair)
    assert abs(Matrix(pair[[0,2]]).det())==1
    assert np.array_equal(q@pair,[0,2])
    for label,v in [('carrier',x),('partner',y),('sum',x+y),
                    ('broken1',I[3]),('broken2',I[3]+I[1])]:
        assert np.gcd.reduce(abs(v))==1
        # Congruent to a rank-three projector in canonical coordinates.
        M = K-np.outer(K@v,K@v)/(v@K@v)
        check(np.sort(np.linalg.eigvals(np.linalg.solve(K,M)).real),np.array([0,1,1,1]))
        R = (q@v)**2/(v@K@v)
        t = .25
        check(q@np.linalg.solve(t*K+M,q),R/t+(q@np.linalg.solve(K,q)-R)/(1+t))
        symmetric = all(np.max(abs(g.T@M@g-M))<1e-8 for g in marked)
        assert symmetric==(not label.startswith('broken'))
        axes.append(dict(axis=label,vector=' '.join(map(str,v)),charge=q@v,
                         norm=v@K@v,residue=R,markedSymmetry=symmetric))


def test(name,sides,counts,weights,matrices,axes):
    with np.load(root/f'data/phase125/{name}max.npz') as data:
        r,b,O = [data[k].astype(int) for k in ('readings','blocks','omega')]
    short = r[b==0]
    group = enumerate_group(short,O)
    base = catalogue(r,b)
    full = [g for g in group if np.array_equal(catalogue(r@g.T,b),base)]
    assert len(full)==len(group)
    assert len(full)==(48 if name=='A' else 10)
    # A finite real invariant line requires a +/-1 eigenvalue for each element.
    witness = next(g for g in full if Matrix(g-I).det() and Matrix(g+I).det()
                   and Matrix(g).charpoly().is_sqf)
    print('Line obstruction', Matrix(witness).charpoly().as_expr())
    print(name,len(r),len(short),len(group),len(full))
    x = short[0]
    q = O@x
    marked = [g for g in full if any(np.array_equal(g@x,s*x) for s in (-1,1))]
    assert len(full)==len(short)*len(marked)
    H = reference(sides)
    for g in full:
        check(g.T@H@g,H)
        assert np.array_equal(g.T@O@g,O)
        matrices.append(dict(surface=name,matrix=' '.join(map(str,g.flat))))
    for label,sub in [('short',group),('all',full),('marked',marked)]:
        orbit = {min(tuple(g@x),tuple(-g@x)) for g in sub}
        counts.append(dict(surface=name,group=label,order=len(sub),orbit=len(orbit),
                           **dimensions(sub)))
        print(counts[-1])
    # A compatible fixed metric from the group alone via the polar construction.
    C = sum(g.T@g for g in full)
    w,V = np.linalg.eigh(C)
    rootC = (V*np.sqrt(w))@V.T
    iC = np.linalg.inv(rootC)
    form = iC@O@iC
    w,V = np.linalg.eigh(-form@form)
    K = rootC@(V*np.sqrt(w))@V.T@rootC
    check(K,H)
    check(K@O@K,O)
    # Solve J^2=-I uniqueness via a commuting matrix with two rotation planes.
    if name=='A':
        D = np.rint(np.sqrt(2)*K).astype(int)
        assert np.array_equal(D@(short.T@short),6*I)
        check(D,np.sqrt(2)*K)
        check(D@O@D,2*O)
        assert all(np.array_equal(g.T@D@g,D) for g in full)
        assert dimensions(full)['bilinear']==2
        assert np.all(np.diag(short@D@short.T)==2)
        axis_tests(x,q,O,D,K,marked,axes)
        for n in (0,1,2,3):
            L = O+n*D
            check(L.T@O@L,(1+2*n*n)*O)
            charges = short@L.T
            gcd = np.gcd.reduce(abs(charges),axis=1)
            assert np.all(gcd==1)
            norms = np.diag(charges@np.linalg.solve(K,charges.T))
            check(norms,(1+2*n*n)*np.sqrt(2))
            weights.append(dict(surface=name,test='source',scale=n,residue=norms[0],
                                fullError=max(np.linalg.norm(g.T@L@g-L) for g in full)))
        print('D',D,'x',x,'Ox',O@x,'Dx',D@x)
    print('K',K)
    # Symplectic squeeze in span(x,Jx), preserving the marked line symmetry.
    J = O@K
    y = J@x
    projector = lambda v: np.outer(v,v@K)/(v@K@v)
    P,Q = projector(x),projector(y)
    for scale in (.5,1,2):
        S = I+(scale-1)*P+(1/scale-1)*Q
        check(S.T@O@S,O)
        for label,G in [('multiply',scale*K),('squeeze',S.T@K@S)]:
            if label=='squeeze':
                check(G@O@G,O)
            for g in marked:
                check(g.T@G@g,G)
            R = q@np.linalg.solve(G,q)
            check(R,(x@K@x)*(scale**2 if label=='squeeze' else 1/scale))
            B = I+np.outer(I[0],I[3])
            check(R,(B.T@q)@np.linalg.solve(B.T@G@B,B.T@q))
            weights.append(dict(surface=name,test=label,scale=scale,residue=R,
                                fullError=max(np.linalg.norm(g.T@G@g-G) for g in full)))
    norms = np.einsum('ij,jk,ik->i',short,K,short)
    check(norms,norms[0])
    print('norm',norms[0])


if __name__=='__main__':
    counts,weights,matrices,axes = [],[],[],[]
    for name,sides in [('A',8),('B',10)]:
        test(name,sides,counts,weights,matrices,axes)
    save('axes',axes)
    save('groups',counts)
    save('responses',weights)
    save('actions',matrices)
