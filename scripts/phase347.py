"""Carrier identifiability. Exact structural tests and conditional radial controls."""
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import csv
import numpy as np
from sympy import Matrix, Rational as R, eye, ones, zeros, sqrt, symbols
from phase332 import patterns, A as adjacency
from phase161 import save
from phase345 import solve, step, charged, modes, ent

out=Path(__file__).resolve().parents[1]/'data'/'phase347'
out.mkdir(exist_ok=True)
I=eye(12)
A=Matrix(adjacency.astype(int).tolist())
L=6*I-A
P=ones(12)/12
Q=I-P
S=Matrix(patterns()[:,1:].astype(int).tolist())
assert S.rank()==6 and L*S==8*S and L.eigenvals()=={0:1,4:3,6:2,8:6}
missing=[(i,j) for i in range(12) for j in range(12) if not (I+A)[i,j]]
with (out.parent/'phase341'/'operations.csv').open() as f:
    perms=[list(map(int,r['sites'].split())) for r in csv.DictReader(f)]
assert len(perms)==48 and all(A.extract(p,p)==A for p in perms)


def dimension(B,fn):
    M=Matrix.hstack(*[Matrix(fn(b)) for b in B])
    free=len(M.nullspace())
    return [len(B),len(B)-free,free]


def classify():
    all_edges=[]
    for i,j in combinations_with_replacement(range(12),2):
        if (I+A)[i,j]:
            T=zeros(12)
            T[i,j]=T[j,i]=1
            all_edges.append(T)
    B=[]
    for j in (0,1,5):
        T=zeros(12)
        for p in perms:
            T[p[0],p[j]]=T[p[j],p[0]]=1
        B.append(T)
    assert B[0]==I and B[1]+B[2]==A
    def full(K):
        M=K*L
        return list(M-M.T)+[M[i,j] for i,j in missing]
    rows=[]
    for name,basis in [('invariant',B),('all_edges',all_edges)]:
        rows.append([name,'full_L',*dimension(basis,full)])
    rows.append(['invariant','scalar_on_balanced',*dimension(B,lambda K:
                    list(K*S-(K*S)[0,0]*S[0,0]*S))])
    rows.append(['invariant','zero_on_balanced',*dimension(B,lambda K:list(K*S))])
    rows.append(['invariant','zero_on_common',*dimension(B,lambda K:list(K*P))])
    assert [r[-1] for r in rows]==[1,1,2,1,2]
    assert all(x==0 for x in full(I))
    save(out,'ranks','basis law parameters rank free',rows)
    p,q,r=symbols('logZ0 logZ8 logM')
    jac=Matrix([r-p/2,(p-q)/2]).jacobian([p,q,r])
    assert jac[:,:2].det()==R(1,4) and jac*Matrix([2,2,1])==zeros(2,1)
    # A mixed cubic response of three distinct balanced factors.
    for a,b,c in combinations(range(10),3):
        t=S[:,a].multiply_elementwise(S[:,b]).multiply_elementwise(S[:,c])
        powers=[]
        for l in (0,4,6,8):
            E=I
            for j in (0,4,6,8):
                if j!=l:
                    E=E*(L-j*I)/(l-j)
            powers.append((t.T*E*t)[0]/12)
        assert sum(powers)==1
        if powers[1]+powers[2]>0:
            save(out,'mixed','a b c common L4 L6 L8',[[a+1,b+1,c+1,*powers]])
            break
    else:
        raise AssertionError('no leakage')


def witness():
    rows=[]
    models=[]
    for name,z0,z8 in [('base',1,1),('only_mb',4,4),('only_ratio',1,4)]:
        models.append((name,z0*P+z8*Q,z8*Q,I))
    for t in (R(-1,12),R(1,12)):
        models.append(('edge'+str(t),I+t*A,(1-2*t)*L/8,I))
    for name,b,m,v in [('rigid',1,1,1),('moved',R(5,4),R(4,5),R(5,4)),
                       ('new_length',1,R(5,4),1)]:
        models.append((name,I/b**2,(R(m)/b)**2*L/8,I))
    for t in (R(-1,16),R(-2,7),1):
        models.append(('vertex'+str(t),I,L/8,I+t*L))
    for name,K,M,V in models:
        assert K==K.T and M==M.T and V==V.T
        assert min(K.eigenvals())>0 and min(M.eigenvals())==0 and M.rank()==11,name
        assert M*P==zeros(12) and V*P==P
        def eigen(B,T):
            x=(B*T)[0,0]/T[0,0]
            assert B*T==x*T
            return x
        b=1/sqrt(eigen(K,P))
        v=eigen(V,S)/sqrt(eigen(K,S))
        m=sqrt(eigen(M,S)/eigen(K,S))
        # Verify contractions of the resolvent at two Euclidean momenta.
        for h in (R(1,3),3):
            D=V.T*(h*K+M).inv()*V
            assert eigen(D,P)==b**2/h and eigen(D,S)==v**2/(h+m**2)
        local=all(K[i,j]==M[i,j]==V[i,j]==0 for i,j in missing)
        full=K.inv()*M==m**2*L/8
        rows.append([name,local,full,K[0,0],(V.T*V)[0,0],b,m,v,m*b,abs(v/b),b**2,v**2])
        yield name,float(b),float(m),float(abs(v))
    save(out,'models','model edge_only full_L kinetic_diagonal source_norm2 b m v mb abs_ratio common_residue balanced_residue',rows)


def radial(models):
    base=solve(1.,2e-5,150.,1e-7)
    for k in (.05,.1):
        base=step(1.,k,2e-5,150.,1e-7,base)
    sol,_=charged(k,1.,lambda y:base.sol(y)[[0,1,4,5]])
    rows=[]
    for n in (100,160):
        cache={}
        for name,b,m,v in models:
            if name=='vertex1':
                continue
            blocks=[]
            for g in (4/3,2):
                w,U=modes(sol,k,b,g,n,40,m,v)
                bits,gap,_=ent(w,U)
                blocks.append([bits,gap,b*w[0]])
            pair=(round(b*m,10),round(v/b,10))
            if pair in cache:
                np.testing.assert_allclose(blocks,cache[pair],atol=2e-7,rtol=0)
            cache[pair]=blocks
            rows.append([name,n,b*m,v/b,3*sum(x[0] for x in blocks),min(x[1] for x in blocks)])
    save(out,'radial','model cells mb abs_ratio bits gap',rows)


if __name__=='__main__':
    classify()
    radial(list(witness()))
