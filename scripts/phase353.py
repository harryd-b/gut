"""Revised Phase 353. Exact tests using the marked octagon and its actions."""
import csv
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import numpy as np
from sympy import Matrix, eye, zeros, diag, ones, I, sqrt, kronecker_product as kron
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase353'
out.mkdir(exist_ok=True)
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
O = X*J*X.T
A = O.multiply_elementwise(O)
G = X.T*X
U = G*J
labels = [6,9,15]
groups = []
for d in labels:
    v = Matrix(list(map(int,format(d,'04b'))))
    groups.append(tuple(i for i,t in enumerate(X*J*v) if t%2==0))
assert sorted(sum(groups,()))==list(range(12))
def pack(t):
    return ' '.join(map(str,t))


def D(t):
    return X.T*diag(*t)*X*J


def bracket(x,y):
    return x*y-y*x


def columns(mats):
    return Matrix.hstack(*(m.reshape(len(m),1) for m in mats))


def star(M):
    return M.conjugate().T


def real_rank(mats):
    c = columns(mats)
    return c.applyfunc(lambda z:z.as_real_imag()[0]).col_join(
        c.applyfunc(lambda z:z.as_real_imag()[1])).rank()


# A. Check all groups, without the binary labelling in the score.
tested = []
hits = []
for g in combinations(range(12),4):
    Y = X[list(g),:]
    err = 3*Y.T*Y-G
    tested.append([pack(g),Y.det(),sum(q*q for q in err)])
    if not any(err):
        hits.append(g)
assert set(hits)==set(groups)
save(out,'quartets','sites determinant squared_residual',tested)
blocks = [X[list(g),:] for g in groups]
F = [Y*blocks[0].inv() for Y in blocks]
K = blocks[0]*J*blocks[0].T
assert K*K==-2*eye(4) and U**2==-18*eye(4)
cross = []
for i,j in product(range(3),repeat=2):
    Q = F[i]*F[j].T
    B = blocks[i]*J*blocks[j].T
    assert Q*Q.T==eye(4) and F[i].T*B*F[j]==K
    assert B.rank()==4
    if i!=j:
        assert all(4*t*t==1 for t in Q)
    cross.append([labels[i],labels[j],pack(Q),pack(B),B.rank()])
save(out,'blocks','first second overlap crossing rank',cross)
aligned = diag(*(f.T for f in F))
p = list(sum(groups,()))
assert aligned*O[p,p]*aligned.T==kron(ones(3),K)
assert aligned*X[p,:]==Matrix.vstack(*([blocks[0]]*3))
assert O.rank()==4 and kron(eye(3),K).rank()==12
assert all(abs(b.det())==2 for b in blocks)
assert columns([diag(*[int(i in group) for i in range(12)]) for group in groups]).rank()==3

assert (X*G.inv()*X.T)==-O**2/18
perturbed = (X.T*diag(2,*([1]*11))*X*J)**2
assert perturbed != eye(4)*perturbed.trace()/4

# Which W directions are invisible in each quartet?
W = Matrix.hstack(*(A-2*eye(12)).nullspace())
axes = []
for g in groups:
    k = W[list(g),:].nullspace()
    assert len(k)==1
    axes.append(W*k[0])
V = Matrix.hstack(*axes)
assert V.T*V==8*eye(3)
T = [-D(v)/2 for v in axes]
metric = -J*U
assert metric.is_positive_definite
for i in range(3):
    assert T[i]**2==-eye(4) and T[i]*T[(i+1)%3]==T[(i+2)%3]
    assert bracket(T[i],U)==zeros(4)
    assert T[i].T*metric+metric*T[i]==zeros(4)
    assert T[i].T*J+J*T[i]==zeros(4)
    assert 3*blocks[i].T*blocks[i]*J==U
    assert V[list(groups[i]),:].T*V[list(groups[i]),:]==4*(eye(3)-eye(3)[:,i]*eye(3)[i,:])
save(out,'axes','label sites missing_W_vector quaternion_matrix',
     [[d,pack(g),pack(v),pack(t)] for d,g,v,t in zip(labels,groups,axes,T)])

# Integral actions on unoriented sites induce signed rotations on W.
actions = []
with (out.parent/'phase310'/'actions.csv').open() as f:
    for row in csv.DictReader(f):
        if row['surface']!='A':
            continue
        g = Matrix(4,4,list(map(int,row['matrix'].split())))
        Y = X*g.T
        P = Matrix(12,12,lambda i,j:int(Y.row(i)==X.row(j) or Y.row(i)==-X.row(j)))
        assert P*P.T==eye(12)
        S = V.T*P.T*V/8
        assert P.T*V==V*S and S.det()==1 and S*S.T==eye(3)
        idx = [groups.index(tuple(sorted(next(j for j in range(12) if P[i,j])
                                         for i in group))) for group in groups]
        assert all(abs(S[j,i])==int(j==idx[i]) for i,j in product(range(3),repeat=2))
        actions.append([pack(g),pack(idx),pack(S)])
assert len(actions)==48 and len(set(t[2] for t in actions))==24
assert set(Counter(t[1] for t in actions).values())=={8}
save(out,'actions','integral permutation rotation',actions)

# Multiplicity metric and crossing form after alignment.
e = ones(3,1)
L = e*e.T
rot = []
colour = []
for i,j in combinations(range(3),2):
    m = eye(3)[:,i]*eye(3)[j,:]
    rot.append(m-m.T)
    colour.extend([m-m.T,I*(m+m.T)])
colour.extend([I*diag(1,-1,0),I*diag(0,1,-1)])
assert all(star(t)==-t and t.trace()==0 for t in colour)
assert real_rank(colour)==8
assert real_rank([bracket(a,b) for a,b in combinations(colour,2)])==8
assert real_rank([bracket(a,b) for a,b in combinations(colour[-2:],2)])==0
def nullity(basis,ops):
    return len(basis)-real_rank([Matrix.vstack(*(bracket(b,t) for t in ops)) for b in basis])


checks = []
for name,basis in [('so3',rot),('su3',colour),('u3',colour+[I*eye(3)])]:
    stable = nullity(basis,[L])
    silent = len(basis)-real_rank([b*e for b in basis])
    independent = nullity(basis,rot)
    checks.append([name,len(basis),stable,silent,stable-silent,independent])
assert checks==[['so3',3,1,1,0,0],['su3',8,4,3,1,0],['u3',9,5,4,1,1]]
save(out,'mixing','algebra metric crossing silent visible commutes_with_rotations',checks)
# Realise complex copy mixing on the real aligned space using K/sqrt(2).
def lift(t):
    return (kron(t.applyfunc(lambda z:z.as_real_imag()[0]),eye(4))+
            kron(t.applyfunc(lambda z:z.as_real_imag()[1]),K/sqrt(2)))


Y = blocks[0]*J
weak = [Y*t*Y.inv() for t in T+[U]]
assert weak[-1]==3*K
actual = kron(L,K)
control = kron(eye(3),K)
assert all(lift(t).T==-lift(t) and bracket(lift(t),control)==zeros(12) for t in colour)
assert columns([bracket(lift(t),actual) for t in colour]).rank()==4
assert columns([lift(t)*kron(e,eye(4)) for t in colour]).rank()==5
assert columns([lift(t) for t in colour]+[kron(eye(3),t) for t in weak]).rank()==12
# Positive control: separate spatial and colour factors and a weak doublet.
for x,y in product(rot,colour):
    assert bracket(kron(x,eye(3)),kron(eye(3),y))==zeros(9)
for y,t in product(colour,weak):
    assert bracket(lift(y),kron(eye(3),t))==zeros(12)
# Genuine separately indexed tensor factors have full rank, unlike the physical line.
assert kron(eye(3),eye(3)).rank()==9
# Positive clock controls and transverse Jacobi flow in curvature -1.
for weights in [(1,1,1),(1,2,3)]:
    assert sum((b.T*b*J*h for b,h in zip(blocks,weights)),zeros(4))==sum(weights)*U/3
D0 = diag(0,1,-1)
assert nullity(rot,[D0])==0
print('quartets',len(tested),hits,'rotations',len(set(t[2] for t in actions)))
print('O rank',O.rank(),'copy rank',kron(eye(3),K).rank(),'mixing',checks)
