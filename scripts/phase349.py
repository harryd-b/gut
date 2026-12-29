"""Exact tests on the archived binary graph and conditional two-Pauli lift."""
from itertools import combinations, product, permutations
from collections import Counter
import csv
from pathlib import Path
import numpy as np
from sympy import Matrix, eye, I, kronecker_product, zeros
from phase348 import labels, removed, pairing, save
from phase332 import patterns

out=Path(__file__).resolve().parents[1]/'data'/'phase349'
out.mkdir(exist_ok=True)
def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

bits=np.array([list(map(int,f'{i:04b}')) for i in range(16)])
J=np.kron(np.eye(2,dtype=int),[[0,1],[-1,0]])
def act(M):
    return tuple((bits@M.T%2)@[8,4,2,1])
def compose(p,q):
    return tuple(p[j] for j in q)
def sign(p):
    return (-1)**sum(i>j for i,j in combinations(p,2))

G={}
for row in read(348,'characters'):
    p=tuple(map(int,row['permutation'].split()))
    G[p]=(int(row['det4']),int(row['det6']))

def signature(ps):
    return sum(1<<i for i,t in enumerate([(1,1),(1,-1),(-1,1),(-1,-1)]) if t in set(ps))


def carrier():
    unit=np.eye(4,dtype=int)
    gen=[unit+np.outer(v,v@J) for v in bits[1:]]
    lifts={act(unit):unit}
    todo=list(lifts)
    for p in todo:
        for t in gen:
            M=t@lifts[p]
            q=act(M)
            if q not in lifts:
                lifts[q]=M
                todo.append(q)
    assert len(lifts)==720 and all(np.array_equal(M.T@J@M,J) for M in lifts.values())
    def holds(p,D):
        return {p[i] for i in D}==D
    def signs(p,D):
        v=[x for x in range(16) if x not in D]
        A=Matrix([[pairing(i,j) for i in v] for j in v])
        L=6*eye(12)-A
        P=eye(12)[[v.index(p[i]) for i in v],:]
        result=[]
        for l in (4,6):
            B=eye(12)
            for e in (0,4,6,8):
                if e!=l:B=B*(L-e*eye(12))/(l-e)
            result.append(int((eye(12)-B+P*B).det()))
        return tuple(result)
    rows=[]
    for p,M in lifts.items():
        if holds(p,removed):
            perm=tuple(labels.index(p[x]) for x in labels)
            w,h=G[perm]
            assert h==sign([p[i] for i in sorted(removed) if i])
            rows.append([w,h,sign(perm),sign(p),' '.join(map(str,M.flat))])
    assert len(rows)==48
    assert all(h==s for w,h,s,_,_ in rows)
    print('lift',Counter(tuple(r[:4]) for r in rows))
    save(out,'lifts','W H sites all_labels matrix',rows)
    rows=[]
    for name in ('A','B'):
        with np.load(out.parent/'phase125'/(name+'max.npz')) as d:
            assert np.array_equal(d['omega'],J)
            short=d['readings'][d['blocks']==0].astype(int)
        mats=[np.array(list(map(int,r['matrix'].split()))).reshape(4,4) for r in read(310,'actions') if r['surface']==name]
        assert all(np.array_equal(M.T@J@M,J) for M in mats)
        group={act(M) for M in mats}
        shorts=list((short%2)@[8,4,2,1])
        if name=='A':
            assert sorted(shorts)==labels
            image={tuple(labels.index(p[i]) for i in labels) for p in group}
            assert image=={p for p,t in G.items() if t[0]==1}
        print(name,len(group),shorts)
        for a,b,c in combinations(range(1,16),3):
            if a^b!=c or pairing(a,b):continue
            D={0,a,b,c}
            sub=[p for p in group if holds(p,D)]
            types=Counter(signs(p,D) for p in sub)
            rows.append([name,a,b,c,int(D==removed),len(group),len(sub),sum(x in D for x in shorts),
                         *[types[t] for t in [(1,1),(1,-1),(-1,1),(-1,-1)]]])
    save(out,'catalogue','surface a b c archived order stabiliser short_hits pp pm mp mm',rows)
    print('catalogue',Counter((r[0],*r[6:]) for r in rows),[r for r in rows if r[4]])


def marks():
    S=patterns().astype(int)
    perms=np.array(list(G))
    rows=[]
    for n in range(11):
        for js in combinations(range(1,11),n):
            T=S[:,js]
            ok=(T[perms]==T).all(axis=(1,2))
            line=(abs((T[perms]*T).sum(axis=1))==12).all(axis=1)
            rows.append([n,' '.join(map(str,js)),sum(ok),signature([G[tuple(p)] for p in perms[ok]]),
                         sum(line),signature([G[tuple(p)] for p in perms[line]])])
    save(out,'marks','count factors signed_order signed_types line_order line_types',rows)
    assert sum(r[0]==2 and r[3]==1 for r in rows)==12
    assert not any(r[2:4]==[12,1] for r in rows)
    for i in range(4):print(i,Counter(tuple(r[2:]) for r in rows if r[0]==i))
    print('min',min(r[0] for r in rows if r[3]==1),min((r[0] for r in rows if r[5]==1),default=None))
    print('single',rows[1:11])
    print('oriented', [r for r in rows if r[2:4]==[12,1]][:4])


def crossing():
    # Exploratory lift from the catalogue. Exact checks with integer projectors.
    with np.load(out.parent/'phase125'/'Amax.npz') as data:
        X=data['readings'][data['blocks']==0].astype(int)
    X=X[np.argsort(X%2@[8,4,2,1])]
    assert list(X%2@[8,4,2,1])==labels
    O=X@J@X.T
    from phase235_core import A
    assert np.array_equal(O**2,A)
    T=O[:,:,None]*O[None,:,:]*O.T[:,None,:]
    sym=[G[p] for p in G if np.array_equal(T[np.ix_(p,p,p)],T)]
    assert len(sym)==24 and all(w==1 for w,h in sym)
    E=np.eye(12,dtype=int)
    L=6*E-A
    P={}
    for l in [0,4,6,8]:
        B=24*eye(12)
        for t in [0,4,6,8]:
            if l!=t:B=B*Matrix((L-t*E).tolist())/(l-t)
        P[l]=np.array(B,int)
        assert np.array_equal(P[l]@P[l],24*P[l])
    rows=[]
    for i,j,k in product(P,repeat=3):
        if i<=j<=k:
            t=np.einsum('ia,jb,kc,abc->ijk',P[i],P[j],P[k],T,optimize=True)
            assert (t*t).sum()%24**6==0
            rows.append([i,j,k,(t*t).sum()//24**6])
    save(out,'crossing','i j k norm2',rows)
    assert [r for r in rows if r[-1]]==[[0,8,8,36],[4,4,4,12],[4,8,8,24]]
    B=T.sum(axis=0)
    assert np.array_equal(B@B,-3*P[8])
    F=np.einsum('ijm,mkl->ijkl',T,T)
    Jac=F+F.transpose(2,0,1,3)+F.transpose(1,2,0,3)
    assert abs(Jac).max()==1
    # Infinitesimal symplectic transvections on the original four-space.
    D=np.array([np.outer(x,x@J) for x in X])
    U=D.sum(0)
    assert np.array_equal(U@U,-18*np.eye(4,dtype=int))
    assert np.array_equal(U.T@J+J@U,np.zeros((4,4)))
    ranks=lambda D:Matrix(D.reshape(-1,16).tolist()).rank()
    assert ranks(D)==10
    parts={i:(P[i]@D.reshape(12,16)).reshape(-1,4,4) for i in P}
    assert [ranks(parts[i]) for i in P]==[1,3,0,6]
    for i,Y in parts.items():
        assert np.array_equal(U@Y,(-1 if i==8 else 1)*Y@U)
    assert np.linalg.eigvalsh(X.T@X).min()>0
    rows=[]
    for i in P:
        for j in P:
            if j<i:continue
            bracket=np.array([x@y-y@x for x in parts[i] for y in parts[j]])
            dest=[l for l in P if (np.einsum('iab,jba->ij',bracket,parts[l])!=0).any()]
            rows.append([i,j,ranks(bracket),' '.join(map(str,dest))])
    save(out,'dyads','i j rank trace_sectors',rows)
    print(rows)
    assert all(np.trace(D[i]@D[j]@D[k])==T[i,j,k] for i,j,k in product(range(12),repeat=3))


def parent():
    local=[eye(2),Matrix.diag(1,-1),Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]])]
    M=[kronecker_product(local[i//4],local[i%4]) for i in range(16)]
    D=sorted(removed-{0})
    projectors=[(eye(4)+a*M[6])*(eye(4)+b*M[9])/4 for a,b in product([1,-1],repeat=2)]
    assert sum(projectors,zeros(4))==eye(4)
    for P in projectors:
        assert P*P==P and P.rank()==1 and all(P*M[i]*P==zeros(4) for i in labels)
    assert all(M[i]*M[j]==M[j]*M[i] for i,j in product(D,repeat=2))
    assert all(sum(pairing(i,j) for i in D)==2 for j in labels)
    rows=[]
    def ad(k):
        cols=[]
        for x in M[1:]:
            Y=(k*x-x*k)/(2*I)
            cols.append([(z*Y).trace()/4 for z in M[1:]])
        return Matrix(cols).T
    for levels in [(0,0,0,0),(0,0,0,1),(0,0,1,1),(0,0,1,2),(0,1,2,3),(0,1,3,7)]:
        K=sum((a*p for a,p in zip(levels,projectors)),zeros(4))
        B=ad(K)
        assert B.T==-B and B.rank()==2*sum(a!=b for a,b in combinations(levels,2))
        assert all(B[:,j-1]==zeros(15,1) for j in D)
        gaps=sorted(abs(i-j) for i,j in combinations(levels,2))
        rows.append([' '.join(map(str,levels)),B.rank(),15-B.rank(),' '.join(map(str,gaps))])
    save(out,'modular','levels moving fixed gaps',rows)
    # Mixing just one off-diagonal direction moves the centraliser.
    assert any(ad(K+M[labels[0]])[:,j-1]!=zeros(15,1) for j in D)
    print('modular',rows)
    # All Jacobi cancellations, split by intermediate projection.
    C=np.zeros((16,16),int)
    for i,j in combinations(range(1,16),2):
        c=int(((M[i]*M[j]-M[j]*M[i])*M[i^j]).trace()/(8*I))
        C[i,j],C[j,i]=c,-c
    rows=[]
    for i,j,k in combinations(labels,3):
        v=[0,0]
        for x,y,z in [(i,j,k),(j,k,i),(k,i,j)]:
            v[int((x^y) in D)]+=C[x,y]*C[x^y,z]
        assert sum(v)==0
        if v[0]:rows.append([i,j,k,i^j^k,*v])
    assert len(rows)==48
    save(out,'repair','i j k label retained omitted',rows)
    # Orient H by squared traceless modular coefficients, modulo sign conventions.
    hrows=[]
    for levels in permutations([0,1,3,7]):
        K=sum((a*p for a,p in zip(levels,projectors)),zeros(4))
        c=[(K*M[i]).trace()/4 for i in D]
        def vand(v):
            ans=1
            for x,y in combinations(v,2):ans*=y-x
            return ans
        orient=vand([x*x for x in c])
        assert abs(orient)*64==abs(vand(levels))
        assert orient==vand([(-x)**2 for x in c])
        hrows.append([' '.join(map(str,levels)),*c,orient,(1 if orient>0 else -1)])
    assert sum(r[-1] for r in hrows)==0
    save(out,'ordering','levels c6 c9 c15 determinant sign',hrows)
    # Nonzero deleted labels index the nontrivial cosets by their annihilator.
    classes=[[int(not pairing(i,d)) for i in labels] for d in D]
    from phase235_core import A
    Y=3*np.array(classes).T-1
    assert np.linalg.matrix_rank(Y)==2 and not (A@Y).any()
    # Anti-commuting sites turn by signed permutation under a diagonal Pauli rotation.
    for d in D:
        p=tuple(labels.index(i^d if pairing(i,d) else i) for i in labels)
        assert G[p][1]==1
        U=eye(4)+I*M[d]
        for i,j in enumerate(p):
            X=U*M[labels[i]]*U.conjugate().T/2
            assert X in [M[labels[j]],-M[labels[j]]]
        print('shear',d,G[p])


if __name__=='__main__':
    carrier()
    marks()
    crossing()
    parent()
