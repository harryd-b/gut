"""Lift obstruction and interval Weyl controls. No fit to modular observations."""
from itertools import combinations
from pathlib import Path
import numpy as np
from sympy import Matrix, zeros, eye, sqrt, Rational
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase351b'
out.mkdir(exist_ok=True)
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
O = X*J*X.T
a = Matrix([-1,1,1]+[0]*9)
assert X.T*a==zeros(4,1) and O.rank()==4
A = np.array(O.tolist(),int)%2
assert len(set(map(tuple,A)))==12 and A.sum(1).min()==6
assert all(any(A[i,k]!=A[j,k] for k in range(12) if k not in (i,j))
           for i,j in combinations(range(12),2))
# Binary elimination, independent of the rational rank.
U = A.copy()
rank = 0
for column in range(12):
    for i in range(rank,12):
        if U[i,column]:
            U[[rank,i]] = U[[i,rank]]
            for j in range(rank+1,12):
                if U[j,column]:
                    U[j] ^= U[rank]
            rank += 1
            break
assert rank==4 and 3*(12+1-rank)>24


def words(ids):
    """Anchor a copy of the first label, insert both ends in all cyclic gaps."""
    if len(ids)==1:
        yield ids*2
        return
    x = ids[-1]
    for w in words(ids[:-1]):
        for i in range(1,len(w)+1):
            for j in range(i,len(w)+1):
                if all(w[i:j].count(y)%2==A[x,y] for y in ids[:-1]):
                    yield w[:i]+(x,)+w[i:j]+(x,)+w[j:]


witness = (0,1,3,8,10,11)
rows = []
for k in range(1,7):
    for ids in combinations(witness,k):
        solutions = set(words(ids))
        assert bool(solutions)==(k<6)
        rows.append([' '.join(map(str,ids)),len(solutions),
                     ' '.join(map(str,min(solutions))) if solutions else ''])
save(out,'lifts','sites rooted_words example',rows)
print('six-site test',rows[-1])

# Distinct ramp slots for endpoints in cyclic order 012012. Each row gives
# plateau height just after a ramp, for orientations +,+,- (up to constants).
V = Matrix([[1,1,1,0,0,0],[0,1,1,1,0,0],[0,0,-1,-1,-1,0]])
R = V-V[:,[5,0,1,2,3,4]]
assert (V-R/2)*R.T==O[:3,:3]
b = a[:3,:]
assert O[:3,:3]*b==zeros(3,1)
# Cost units set by equal ramp shape at unit speed. The second test uses
# positive speeds on each support with smooth transitions in the gaps.
costs = []
for name,speeds in [('uniform',[1]*6),('warped',[1,2,3,4,5,6])]:
    G = R*Matrix.diag(*speeds)*R.T
    cost = (b.T*G*b)[0]
    assert cost==sum(speeds)
    costs.append([name,*G.diagonal(),cost])
save(out,'ramps','speed d0 d1 d2 triple',costs)
print(costs)

# Each q,p pair is one disjoint interval packet, symplectic area one,
# derivative Gram k I. See the report for the smooth construction.
P = -O**2/18
assert P*P==P and P*O==O
Q = P*sqrt(sqrt(18)/2)
T = -O/sqrt(2*sqrt(18))
edges = [(i,j) for i,j in combinations(range(12),2) if O[i,j]]
E,F = zeros(12,len(edges)),zeros(12,len(edges))
for l,(i,j) in enumerate(edges):
    E[i,l],F[j,l] = 1,O[i,j]
blocks = []
for q,p,k in [(Q,T,sqrt(18)),(E,F,1)]:
    assert (q*p.T-p*q.T).applyfunc(lambda x:x.simplify())==O
    blocks.append(k*(q*q.T+p*p.T))
assert blocks==[-O**2,6*eye(12)]
rows = []
for u in [0,Rational(1,4),Rational(1,2),1]:
    G = (1-u)*blocks[0]+u*blocks[1]
    assert set(G.diagonal())=={6} and (a.T*G*a)[0]==18*u
    rows.append([u,G.rank(),G[0,0],(a.T*G*a)[0],-O[0,1]*G[0,1]/6])
save(out,'interval','edge_weight rank single triple slope01',rows)
print(rows)

# Equal unit translations of disjoint translates of a unit-cost bump.
def shift(f):
    return Matrix([0,*f[:-1]])


f = eye(4)[:,0]
for g,expected in [(f,0),(eye(4)[:,2],4)]:
    residual = f+shift(g)-g-shift(f)
    assert residual.dot(residual)==expected
