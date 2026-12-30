"""Exact Phase 356 tests on derived representations and labelled controls."""
from itertools import combinations, product, permutations
from pathlib import Path
import csv
import numpy as np
from sympy import (Matrix, eye, zeros, diag, I, sympify, Rational, sqrt,
                   kronecker_product as kron, SparseMatrix)
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase356'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def mat(s,n):
    return Matrix(n,n,[sympify(t) for t in s.split()])


def comm(a,b):
    return a*b-b*a


def cols(seq):
    return Matrix.hstack(*(m.reshape(len(m),1) for m in seq))


def central(ops):
    n = ops[0].rows
    eq = Matrix.vstack(*(kron(g,eye(n))-kron(eye(n),g.T) for g in ops))
    return [v.reshape(n,n) for v in eq.nullspace()]


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
O = X*J*X.T
G = read(354,'generators')
names = [r['name'] for r in G]
D = [mat(r['carrier4_row_major'],4) for r in G]
V = [mat(r['vector5_row_major'],5) for r in G]
Adj = [zeros(10) for _ in D]
for r in read(354,'brackets'):
    i,j = names.index(r['left']),names.index(r['right'])
    c = Matrix([int(r[n]) for n in names])
    for ops in (D,V):
        assert cols(ops)*c==cols([comm(ops[i],ops[j])])
    Adj[i][:,j],Adj[j][:,i] = c,-c
for i,j in combinations(range(10),2):
    assert cols(Adj)*Adj[i][:,j]==cols([comm(Adj[i],Adj[j])])
assert cols(D).rank()==10 and all(t.T*J+J*t==zeros(4) for t in D)
B = mat(read(354,'vector')[-1]['matrix4'],4)
assert B**2==-eye(4) and B.T*J*B==-J
assert all(D[4+i]==-D[i]*B for i in range(3))
assert all(B*g==-g*B for g in D[3:4]+D[7:])
p = (eye(4)-I*B)/2
assert p*p==p and p.rank()==2 and p.conjugate()==eye(4)-p
assert all(p*g==g*p for g in D[:3]+D[4:7])
assert all(p*g==g*(eye(4)-p) for g in D[3:4]+D[7:])
rows = []
for name,ops in [('carrier_rot',D[:3]),('carrier_Lorentz',D[:3]+D[4:7]),
                 ('carrier_full',D),('vector_full',V),('adjoint_full',Adj),
                 ('two_real_copies',[diag(t,t) for t in D])]:
    # Scaling the irrational generator rows does not change their kernels.
    scaled = [t*sqrt(2) if t.has(sqrt(2)) else t for t in ops]
    basis = central(scaled)
    skew = '-'
    if ops[0].rows in [4,8]:
        form = J if ops[0].rows==4 else diag(J,J)
        skew = len(basis)-cols([m.T*form+form*m for m in basis]).rank()
    rows.append([name,len(basis),skew])
assert [r[1] for r in rows]==[4,2,1,1,1,4]
print('centralisers',rows,flush=True)
save(out,'centralisers','action real_dimension canonical_dimension',rows)

# Harmonic tests. Occupation polynomials in the two modes of a single
# system or in the +/- combinations of two independently labelled systems.
def monomials(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for m in monomials(n-i,k-1):
                yield (i,)+m


def lower(states,terms):
    targets = {}
    entries = {}
    for j,m in enumerate(states):
        for i,k in terms:
            c = m[i]*(m[k]-int(i==k))
            if not c:
                continue
            t = list(m)
            t[i] -= 1
            t[k] -= 1
            idx = targets.setdefault(tuple(t),len(targets))
            entries[idx,j] = entries.get((idx,j),0)+c
    return SparseMatrix(len(targets),len(states),entries)


levels = []
for n in range(13):
    for copies in [1,2]:
        basis = list(monomials(n,2*copies))
        terms = [[(0,0)],[(1,1)],[(0,1)]] if copies==1 else [
            [(0,2)],[(1,3)],[(0,3),(1,2)]]
        eq = SparseMatrix.vstack(*(lower(basis,t) for t in terms))
        # Exact sparse rank. Pair lowering has no upper boundary terms.
        nul = eq.cols-eq.to_DM().rank()
        expected = (n+1 if n<2 else 0) if copies==1 else (
            1 if n==0 else 2*(n+1)+int(n==2))
        assert nul==expected
        levels.append([copies,n,len(basis),nul])
save(out,'lowest','copies degree total_dimension joint_lowering_kernel',levels)
# Symmetric carrier powers: simultaneous fixed space of the transvections
# along e1-perp. Verify by the nonzero directional derivatives on polynomials.
f = eye(4)[:,0]
perp = (f.T*J).nullspace()
assert cols([t*t.T*J*f for t in perp])==zeros(4,3)
assert Matrix.vstack(*(t.T*J for t in perp)).nullspace()==[f]

# Additional ordered tensor slots. Three contraction channels on V^tensor3.
maps = []
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
    maps.append(Matrix.hstack(*(J[a[i],a[j]]*eye(4)[:,a[k]]
                               for a in product(range(4),repeat=3))))
assert cols(maps).rank()==3 and Matrix.vstack(*maps).rank()==12
for t in D:
    action = kron(t,eye(16))+kron(eye(4),t,eye(4))+kron(eye(16),t)
    assert all(m*action==t*m for m in maps)
# Solve for every equivariant map before and after slot symmetrisation.
constraints = []
for t in D:
    t = SparseMatrix(t*sqrt(2) if t.has(sqrt(2)) else t)
    a = kron(t,eye(16))+kron(eye(4),t,eye(4))+kron(eye(16),t)
    constraints.append(SparseMatrix(kron(t,eye(64))-kron(eye(4),a.T)))
assert SparseMatrix.vstack(*constraints).to_DM().rank()==253
slot = list(product(range(4),repeat=3))
summed = zeros(64)
alternating = zeros(64)
for perm in permutations(range(3)):
    order = [slot.index(tuple(v[i] for i in perm)) for v in slot]
    sign = (-1)**sum(i>j for i,j in combinations(perm,2))
    summed += eye(64)[:,order]
    alternating += sign*eye(64)[:,order]
projectors = [eye(64),summed/6,alternating/6,eye(64)-(summed+alternating)/6]
slot_rows = []
for label,proj in zip(['ordered','symmetric','alternating','mixed'],projectors):
    assert proj*proj==proj
    slot_rows.append([label,proj.rank(),cols([m*proj for m in maps]).rank()])
assert [r[2] for r in slot_rows]==[3,0,1,2]
save(out,'slots','sector real_dimension carrier_multiplicity',slot_rows)
# Compact control on explicit multiplicities. Product on common 3 x 2 index.
def su(n):
    b = []
    for i,j in combinations(range(n),2):
        m = eye(n)[:,i]*eye(n)[j,:]
        b += [m-m.T,I*(m+m.T)]
    b += [I*(eye(n)[:,i]*eye(n)[i,:]-eye(n)[:,i+1]*eye(n)[i+1,:]) for i in range(n-1)]
    return b


colour = [kron(t,eye(2)) for t in su(3)]
weak = [kron(eye(3),t) for t in su(2)]
control = colour+weak+[I*eye(6)]
assert cols(control).rank()==12 and all(a.H==-a for a in control)
assert all(comm(x,y)==zeros(6) for x,y in product(colour,weak))
assert all(comm(kron(t,eye(4)),kron(eye(6),d))==zeros(24) for t,d in product(control,D))
# In the ordered oscillator control the full twofold multiplicity splits
# into opposite exchange parities. The other three labels below are
# independent copy counts, not degrees or site counts.
swap = Matrix([[0,1],[1,0]])
assert cols([comm(m,swap) for m in su(2)+[I*eye(2)]]).rank()==2
assert comm(kron(swap,eye(4)),diag(B,B))==zeros(8)
leg = B*J
sigma = (-2*D[3]*J).row_join(leg/4).col_join((-leg/4).row_join(-2*D[3]*J))
turn = kron(Matrix([[0,1],[-1,0]]),eye(4))
flip = kron(swap,eye(4))
assert turn*sigma*turn.T==sigma and flip*sigma*flip.T!=sigma

# Mirror check in the shared canonical model, with the ground covariance.
silent = [(int(r['i']),int(r['j'])) for r in read(355,'silent')]
Q = -O**2
assert all(O[i,j]==Q[i,j]==0 for i,j in silent)
mixed = X*J*B*X.T
assert mixed.rank()==4 and all(mixed[i,i]==0 for i in range(12))
parts = []
for flips in product([0,1],repeat=6):
    a = [pair[t] for pair,t in zip(silent,flips)]
    b = [pair[1-t] for pair,t in zip(silent,flips)]
    m = O[a,b]
    parts.append([' '.join(map(str,a)),' '.join(map(str,b)),sum(int(t!=0) for t in m),
                  m.rank(),O[a,a].rank(),O[b,b].rank()])
assert min(t[2] for t in parts)>0
save(out,'partners','first second noncommuting mixed_rank first_rank second_rank',parts)
print('partition count, mixed range',len(parts),min(t[2] for t in parts),max(t[2] for t in parts))

# Imported target only. Left-handed convention, Y in Q=T3+Y.
target = [('Q',3,2,1,1),('uc',3,1,-1,-4),('dc',3,1,-1,2),('L',1,2,0,-3),('ec',1,1,0,6)]
anomalies = []
for label,c,w,orientation,s in target:
    y = Rational(s,6)
    anomalies.append([label,y,c*w,orientation*w,int(c==3)*w*y,int(w==2)*c*y,
                      c*w*y**3,c*w*y,int(w==2)*c])
totals = [sum(r[i] for r in anomalies) for i in range(2,9)]
assert totals==[15,0,0,0,0,0,4]
save(out,'benchmark','field Y Weyl_components SU3_cubic SU3_squared_Y SU2_squared_Y Y_cubic gravity_Y doublets',
     anomalies+[['sum','-',*totals]])
print('target only',totals)
