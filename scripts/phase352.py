"""Exact commutants for the Phase 349 products. Run from repository root."""
from pathlib import Path
from itertools import product, combinations
import numpy as np
from sympy import Matrix, eye, zeros, diag, GramSchmidt, kronecker_product as kron
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase352'
out.mkdir(exist_ok=True)
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
O = X*J*X.T
A = O.multiply_elementwise(O)
sectors = [GramSchmidt((A-l*eye(12)).nullspace()) for l in [6,2,0,-2]]
C,W,H,R = sectors
assert list(map(len,sectors))==[1,3,2,6]
C = [Matrix.ones(12,1)]
U = X.T*X*J
assert U**2==-18*eye(4)


def D(v):
    return X.T*diag(*v)*X*J


def L(v):
    # column j is [v,e_j]_T
    return O.multiply_elementwise(O*diag(*v)*O).T


def comm(x,y):
    return x*y-y*x


def columns(mats):
    return Matrix.hstack(*(m.reshape(len(m),1) for m in mats))


def pack(m):
    return ' '.join(map(str,m))


v = C+W+R+H
labels = ['U','W1','W2','W3']+['R'+str(i+1) for i in range(6)]+['H1','H2']
d = list(map(D,v))
assert d[0]==U and all(m.T*J+J*m==zeros(4) for m in d)
assert d[-2:]==[zeros(4)]*2 and columns(d).rank()==10
save(out,'basis','name site_vector dyad_row_major',[[n,pack(t),pack(m)] for n,t,m in zip(labels,v,d)])
B = columns(d[:10])
left = (B.T*B).inv()*B.T


def ad(m):
    raw = columns([comm(m,t) for t in d[:10]])
    result = left*raw
    assert B*result==raw
    return result


adj = list(map(ad,d))
assert all(comm(U,t)==zeros(4) for t in d[:4])
assert all(U*t+t*U==zeros(4) for t in d[4:10])
assert columns([comm(x,y) for x,y in combinations(d[1:4],2)]).rank()==3
assert columns([comm(x,y) for x,y in combinations(d[4:10],2)]).rank()==4
assert all(m[:4,4:]==zeros(4,6) and m[4:,:4]==zeros(6,4) for m in adj[:4])
mixed = []
for i,j in product(range(4),range(4,12)):
    m = comm(d[i],d[j])
    mixed.append([labels[i],labels[j],int(m!=zeros(4)),pack(m),pack(adj[i][:,j]) if j<10 else pack(zeros(10,1))])
assert sum(row[2] for row in mixed)==24 and comm(d[1],d[4])[0,3]==-2
save(out,'mixed','left right nonzero commutator_row_major coordinates_U_W_R',mixed)
print('witness',mixed[8])
assert all(Matrix.vstack(*(m[4:,4:] for m in group)).rank()==6
           for group in [adj[:1],adj[1:4],adj[:4]])
# Normalise W1 to rotation frequency 1 in the weak adjoint.
w = adj[1][1:4,1:4]
r = adj[1][4:,4:]
z = adj[0][4:,4:]
s = -(w*w).trace()/2
assert s>0 and w**3==-s*w and r**3==-s*r and r.rank()==4
assert z*z==-72*eye(6) and comm(r,z)==zeros(6)
assert (z*r).trace()==0 and (z*r*r).trace()==0
print('s',s,'weak basis',pack(W[0]),'R1',pack(R[0]))
save(out,'weights','space generator characteristic_polynomial rank',
     [[name,g,str(t.charpoly('x').as_expr().factor()),t.rank()]
      for name,g,t in [('W','W1',w),('R','W1',r),('R','U',z),('R','U_times_W1',z*r)]])

# Check the actual site maps against the carrier structure constants.
ell = list(map(L,v))
assert ell[-2:]==[zeros(12)]*2
defect = []
for i,j in combinations(range(4),2):
    target = sum((adj[i][k,j]*ell[k] for k in range(4)),zeros(12))
    assert comm(adj[i],adj[j])==sum((adj[i][k,j]*adj[k] for k in range(4)),zeros(10))
    for sign in [1,-1]:
        error = comm(ell[i],ell[j])-sign*target
        defect.append([labels[i],labels[j],sign,error.rank(),
                       *(columns([error*t for t in space]).rank() for space in [W,R,H])])
save(out,'site','left right sign rank W R H',defect)
print('site defects',defect[:2],defect[6:8])
assert all(row[3]==(0 if row[0]=='U' else 2 if row[2]==1 else 4) for row in defect)
assert all(ell[i]*t==zeros(12,1) for i in range(4) for t in C+H)
# Full centralisers via row-major vectorisation. Restrict additional forms explicitly.
results = []
def central(name,ops,expected=None,form=None):
    n = ops[0].rows
    for label,group in [('weak',ops[1:]),('singlet',ops[:1]),('both',ops)]:
        equations = Matrix.vstack(*(kron(t,eye(n))-kron(eye(n),t.T) for t in group))
        basis = [b.reshape(n,n) for b in equations.nullspace()]
        assert all(comm(b,t)==zeros(n) for t in group for b in basis)
        dim = len(basis)
        if expected and label=='both':
            assert dim==expected
        restricted = '-'
        if form is not None:
            restricted = dim-columns([t.T*form+form*t for t in basis]).rank()
        # Row reduce commutators as they arrive, without building a wide matrix.
        pivots = {}
        for a,b in combinations(basis,2):
            row = comm(a,b).todok()
            while row:
                j = min(row)
                c = row[j]
                if j not in pivots:
                    pivots[j] = {k:v/c for k,v in row.items()}
                    break
                for k,v in pivots[j].items():
                    y = row.get(k,0)-c*v
                    if y:
                        row[k] = y
                    else:
                        row.pop(k,None)
        derived = len(pivots)
        if label=='both' and name=='site_tensor':
            # A symmetry of the product must additionally obey Leibniz.
            site = [L(eye(n)[:,i]) for i in range(n)]
            defects = columns([Matrix.vstack(*(comm(b,t)-L(b[:,i])
                                               for i,t in enumerate(site))) for b in basis])
            skew = columns([b+b.T for b in basis])
            counts = [dim,dim-skew.rank(),dim-defects.rank(),
                      dim-defects.col_join(skew).rank()]
            print('product test',counts)
            save(out,'product','all skew derivations skew_derivations',[counts])
        results.append([name,label,dim,restricted,derived])
        print(*results[-1],flush=True)


central('carrier',d[:4],2,J)
central('adjoint',adj[:4],4)
central('site_tensor',ell[:4],None,eye(12))
central('adjoint_plus_trivial_H',[diag(t,zeros(2)) for t in adj[:4]],12)
# Passive symplectic frame change and a supplied multiplicity positive control.
g = eye(4)+X[0,:].T*X[0,:]*J
assert g.T*J*g==J
assert all(g*t*g.inv()==(X*g.T).T*diag(*a)*(X*g.T)*J for t,a in zip(d,v))
central('three_copies',[kron(eye(3),t) for t in d[:4]],18,kron(eye(3),J))
save(out,'centralisers','space demand real_dimension form_preserving derived_dimension',results)
