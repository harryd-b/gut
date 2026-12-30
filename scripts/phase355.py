"""Exact Phase 355 tests. No state selected by its output sign."""
from pathlib import Path
import csv
from itertools import combinations, product
from collections import Counter
import numpy as np
from sympy import (Matrix, eye, zeros, diag, sqrt, Rational, sympify, symbols,
                   expand, simplify, linear_eq_to_matrix)
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase355'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def mat(s):
    return Matrix(4,4,[sympify(t) for t in s.split()])


def pack(m):
    return ' '.join(map(str,m))


def norm(z):
    return simplify((z*z).trace()/4)


def strip(z):
    return z-eye(4)*z.trace()/4


def zero(m):
    return all(expand(x)==0 for x in m)


def bracket(g,h):
    return g*h-h*g


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
O = X*J*X.T
G = X.T*X
C = G*J/sqrt(18)
L = -C*J
I = eye(4)
assert L.is_positive_definite and L*J*L==J
gamma = [mat(r['matrix4']) for r in read(354,'vector')]
gen = {r['name']:mat(r['carrier4_row_major']) for r in read(354,'generators')}
rot = [gen[f'L{i}'] for i in [1,2,3]]
E = gen['E']
assert E==C/2
A,B = gamma[3:]
assert bracket(E,A)==B and bracket(E,B)==-A
dyads = [X.row(i).T*X.row(i)*J for i in range(12)]
pairs = {}
for r in read(354,'pair_vectors'):
    i,j = int(r['i']),int(r['j'])
    z = strip(dyads[i]*dyads[j]+dyads[j]*dyads[i])
    assert z==mat(r['traceless_matrix']) and 4*norm(z)==O[i,j]**4
    if any(z):
        pairs[i,j] = z
assert len(pairs)==36
Q = -O**2
for weights in [lambda i,j:1,lambda i,j:O[i,j]**2,lambda i,j:Q[i,j]**2,
                lambda i,j:Q[i,j]**2-18*O[i,j]**2]:
    assert sum((weights(*p)*s for p,s in pairs.items()),zeros(4))==zeros(4)

# Exhaust all unordered sums. Determine the geometry only after scoring.
groups = [tuple(map(int,r['sites'].split())) for r in read(353,'axes')]
rows,negative = [],[]
for (p,u),(q,v) in combinations(pairs.items(),2):
    m = u+v
    n = norm(m)
    which = tuple(sorted(p+q))
    axis = 1 if m==B else -1 if m==-B else 0
    rows.append([*p,*q,n,int(not any(m)),int(which in groups),axis])
    if n<0:
        assert axis and which in groups and (u*v).trace()==-3
        negative.append((p,q))
assert len(rows)==630 and len(negative)==6
assert all(bool(row[-2])==bool(row[-1]) for row in rows)
save(out,'sums','i j k l norm_squared zero quartet axis_sign',rows)
stats = Counter((r[4],r[5]) for r in rows)
print('pair sums',stats,'negative',negative)

def span(mats):
    return Matrix.hstack(*(m.reshape(len(m),1) for m in mats))


def fixed(actions):
    return Matrix.vstack(*(span([bracket(t,g) for g in gamma]) for t in actions)).nullspace()


group = [mat(r['matrix']) for r in read(310,'actions') if r['surface']=='A']
assert len(group)==48 and not fixed(group)
assert len(fixed(rot))==2 and len(fixed([E]))==3 and not fixed(rot+[E])
signs = []
for t in group:
    s = 1 if t*B==B*t else -1
    assert t*B==s*B*t and t*A==s*A*t
    p = []
    for h in groups:
        targets = {j for i in h for j in range(12) if X.row(i)*t.T in [X.row(j),-X.row(j)]}
        p.append(groups.index(tuple(sorted(targets))))
    parity = (-1)**sum(i>j for i,j in combinations(p,2))
    signs.append([pack(t),pack(p),parity,s])
print('sign character',Counter((r[2],r[3]) for r in signs))
assert all(r[2]==r[3] for r in signs)
assert Counter(r[3] for r in signs)=={1:24,-1:24}
save(out,'signs','action quartet_permutation parity event_sign',signs)
# Exploratory reconstruction using only the 354 silent pairs and shortest X.
silent = [(i,j) for i,j in combinations(range(12),2) if O[i,j]==Q[i,j]==0]
assert len(silent)==6 and sorted(sum(silent,()))==list(range(12))
assert all(any(i in h and j in h for h in groups) for i,j in silent)
partner = dict(silent+[(j,i) for i,j in silent])
dest = np.array(list(product([-1,1],repeat=12)),dtype=np.int64)[:,:,None]*np.array(
    X[[partner[i] for i in range(12)],:].tolist(),dtype=np.int64)
assert Q==18*X*G.inv()*X.T
consistent = dest[(np.array(Q.tolist(),dtype=np.int64)@dest==18*dest).all((1,2))]
maps = [(G.inv()*X.T*Matrix(y.tolist())).T for y in consistent]
assert len(maps)==2 and B in maps and -B in maps
assert B*B==-I and B.T*J*B==-J and B.T*L.inv()*B==L.inv()
assert [z for z in gamma if z*C==-C*z]==[A,B]
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    allx,blocks = data['readings'].astype(int),data['blocks'].astype(int)
def distribution(x):
    return Counter((int(k),min(tuple(r),tuple(-r))) for k,r in zip(blocks,x))
delta = distribution(allx)-distribution(allx@np.array(B.T.tolist(),dtype=int))
loss = Counter()
for (k,_),count in delta.items():
    loss[k] += count
print('silent pairs',silent,'mismatches',sum(loss.values()),'of',len(allx))
assert not loss and len(allx)==11810 and len(set(blocks))==87
save(out,'catalogue','block rows unmatched',[[k,n,loss[k]] for k,n in sorted(Counter(blocks).items())])
save(out,'silent','i j sign_to_B',[[i,j,int(B*X.row(i).T==X.row(j).T)*2-1] for i,j in silent])
# Ordered covariance. Products are centred. The trace component is removed.
def event(w):
    return strip(-(w-w.T)*J/2)


u,v = Matrix(symbols('u:4')),Matrix(symbols('v:4'))
assert expand(norm(event(u*v.T))-(u.T*J*v)[0]**2/16)==0
w = Matrix(4,4,symbols('w:16'))
def solutions(ops):
    equations = [a for t in ops for a in t*w+w*t.T]
    return linear_eq_to_matrix(equations,list(w))[0].nullspace()


iso = solutions(rot)
assert len(iso)==4 and len(solutions(rot+[E]))==2
assert span([L,J,A*J,B*J]+[t.reshape(4,4) for t in iso]).rank()==4
assert event(L)==event(J)==zeros(4) and event(A*J)==A and event(B*J)==B
assert all(event(t*B*J*t.T)==t*B*t.inv() for t in group)
assert zero(bracket(C,event((w+w.T)*C.T)))

# Two independent canonical carriers. Vacuum variance 1/2, marginals nu L.
# Verify squared symplectic eigenvalues via characteristic polynomials.
omega = diag(J,J)
pt = diag(J,-J)
nu = 1
tvar = symbols('x')
controls = []
for case,g,t in [('product',B,0),('weak',B,Rational(1,4)),('strong',B,Rational(3,4)),
                 ('exchanged',-B,Rational(3,4)),('quarter',A,Rational(3,4)),
                 ('rotated_leg',B,Rational(3,4)),('positive',gamma[0],Rational(1,4))]:
    W = t*g*J
    twist = 2*rot[0] if case=='rotated_leg' else I
    assert twist*L*twist.T==L and twist*J*twist.T==J
    W = W*twist.T
    sigma = (nu*L).row_join(W).col_join(W.T.row_join(nu*L))
    assert sigma.is_positive_definite
    normal = (tvar**2+nu**2-t**2)**4
    split = ((tvar**2+(nu-t)**2)*(tvar**2+(nu+t)**2))**2
    if case=='positive':
        normal,split = split,normal
    assert expand((sigma*omega).charpoly('x').as_expr()-normal)==0
    assert expand((sigma*pt).charpoly('x').as_expr()-split)==0
    a,b = sqrt(nu**2-t**2),nu-t
    if case=='positive':
        a,b = b,a
    assert a>=Rational(1,2)
    if t<=Rational(1,4):
        assert (sigma-diag(L,L)/2).is_positive_definite
    z = event(W)
    if case in ['product','rotated_leg']:
        assert z==zeros(4)
    else:
        assert z==t*g
    if case!='positive':
        drift = sigma*omega
        assert drift*sigma+sigma*drift.T==zeros(8)
        assert drift**2==-(nu**2-t**2)*eye(8)
    controls.append([case,t,norm(z),a,b,int(bool(b<Rational(1,2))),pack(z)])
save(out,'states','case t norm_squared min_symplectic min_partial_transpose NPT event',controls)
print('states',[c[:6] for c in controls])
# Finite symplectic displacement and the relative sign of the clock.
P = 2*gen['P1']
assert P*P==I
h = (5*I+3*P)/4
assert zero(h.T*J*h-J)
shift = (h*B*h.inv()).applyfunc(simplify)
assert zero(event(h*B*J*h.T)-shift) and norm(shift)==-1
assert simplify((shift*B).trace()/4)==-Rational(17,8)
assert (bracket(C,B))==-2*A
print('negative orbit overlap',-(shift*B).trace()/4)
