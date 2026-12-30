"""Phase 363: exact crossing channels and the rotation required by the quartic."""
from pathlib import Path
import csv
from math import factorial
from collections import Counter
import sympy as s
import numpy as np
from phase161 import save
from phase235_core import L

out = Path(__file__).resolve().parents[1]/'data'/'phase363'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'].astype(int)
    block = data['blocks']
    J = data['omega'].astype(int)
X = x[block==0]
X = X[np.argsort(X%2@[8,4,2,1])]
U = X.T@X@J
assert np.array_equal(U@U,-18*np.eye(4))
mask = (x%2==0).all(axis=1)
W = x[mask]//2
labels = block[mask]
C = W@J@X.T
B = W@U.T@J@X.T
assert set(np.unique(C))==set(range(-2,3)) and len(W)==698
I = s.eye(12)
lap = s.Matrix(L.tolist())
P = {}
for k in (0,4,6,8):
    p = I
    for j in (0,4,6,8):
        if j!=k:
            p = p*(lap-j*I)/(k-j)
    P[k] = p

h1,h2 = [s.Matrix([s.Rational(a) for a in r['site_vector'].split()])
         for r in read(352,'basis') if r['name'].startswith('H')]
T = (h1*h2.T-h2*h1.T)/(h1.norm()*h2.norm())
seed = s.Matrix([1 if a=='+' else -1 for a in read(329,'signs')[1]['pattern']])
D = s.diag(*seed)
E = T+D*T*D
assert E.T==-E and E**3==-E and E*lap==lap*E
v = s.Matrix([-2,1,1,1,0,0,-1,0,0,0,1,0])
ones = s.ones(12,1)
hidden = ones+h1+2*h2


def torque(z):
    return s.simplify(-z.applyfunc(lambda a:a**3).dot(E*z))


def rank(a):
    # Exact rank after removing duplicate rows.
    return s.Matrix(np.unique(a.astype(int),axis=0).tolist()).rank()


assert torque(v)==-s.sqrt(3) and torque(hidden)!=0
assert s.Matrix(C.tolist())*v==s.zeros(len(C),1)
assert s.Matrix((C**2).tolist())*s.Matrix.hstack(h1,h2)==s.zeros(len(C),2)
assert s.Matrix((C**2).tolist())*(hidden-ones)==s.zeros(len(C),1)
print('torques',torque(v),torque(hidden))
ranks = []
for k in [*np.unique(labels),'all']:
    c = C if k=='all' else C[labels==k]
    ranks.append([k,len(c),*[rank(c**j) for j in range(1,5)],rank(abs(c)),
                  rank(abs(c)==1),rank(abs(c)==2)])
save(out,'ranks','block count linear square cube fourth absolute unit double',ranks)
assert ranks[-1][2:]==[4,10,12,12,12,12,12]
assert [r[0] for r in ranks[:-1] if r[5]==12]==[37,52,60,83]
print('all ranks',ranks[-1])
clock = []
for d in range(1,5):
    F = C**d
    G = d*C**(d-1)*B
    clock.append([d,rank(F),rank(G),rank(np.column_stack((F,G)))])
save(out,'motion','power static derivative joined',clock)
print('motion',clock)

# Calibrate on the maximal absolute crossing, independently in each complete group.
matches = []
for k in (37,52,60,83):
    c,b = C[labels==k],B[labels==k]
    H = (abs(c)==2).astype(int)
    mult = len(c)//12
    assert np.array_equal(H.T@H,mult*np.eye(12)) and np.all(H.sum(axis=1)==1)
    assert np.all(b[H==1]==0)
    for i,site in zip(np.flatnonzero(mask)[labels==k],H.argmax(axis=1)):
        matches.append([k,i,site])
    # C(t) = c cos t + b sin t / sqrt(18).
    # F is sqrt(18) times the derivative of the decoded interpolant.
    current = s.Matrix((H.T@((4*c**3-2*c)*b)).tolist())/(12*mult)
    if k==37:
        F = current
        C0,B0,H0 = c,b,H
    assert F==current
save(out,'matching','block archive_row site',matches)
assert F.T==-F and F**2==-8*P[8] and F*P[8]==F
assert (F*E-E*F).rank()==4 and E.rank()==4
X0,J0,U0 = map(lambda t:s.Matrix(t.tolist()),(X,J,U))
def dyad(z):
    return X0.T*s.diag(*z)*X0*J0


for j in range(12):
    q = dyad(I[:,j])
    assert U0*q-q*U0==-3*dyad(F[:,j])
print('rotation ranks',F.rank(),E.rank(),(E*F-F*E).rank())

# Resolve the exact finite map on each graph band. u = cos^2(t).
u = s.symbols('u')
assert np.all(B0%6==0)
b = B0//6
c = C0
def decode(a):
    return s.Matrix((H0.T@a).tolist())/24


even = (decode(c**4)*u**2+12*decode(c**2*b**2)*u*(1-u)
        +4*decode(b**4)*(1-u)**2-decode(c**2)*u-2*decode(b**2)*(1-u))
odd = 4*decode(c**3*b)*u+8*decode(c*b**3)*(1-u)-2*decode(c*b)
bands = []
residual = even
for k,p in P.items():
    f = s.factor((p*even).trace()/p.trace())
    bands.append([k,str(f),str(f.subs(u,0))])
    residual -= p*f
Z = residual.subs(u,s.Rational(1,2))*4
assert (residual-u*(1-u)*Z).applyfunc(s.expand)==s.zeros(12)
assert Z.T==Z and Z*Z==P[8] and Z*F==-F*Z and P[8]*Z==Z
g = s.factor((F.T*odd).trace()/(F.T*F).trace())
assert (odd-g*F).applyfunc(s.expand)==s.zeros(12)
print('band polynomials',bands,'odd times sqrt(2) cos sin',g)
save(out,'bands','eigenvalue scalar_polynomial quarter_turn',bands)
print('quarter turn',np.unique(B), rank(B**4),rank(B0**4))
assert rank(B0**4)==10
assert (s.Matrix((B0**2).tolist())*P[6]).is_zero_matrix
# Follow-up: determinants of selected full-archive minors in the tangent chart.
# Bareiss determinants at 49 integers determine polynomials of degree <= 48.
t = s.Symbol('t')
minors = []
common = s.Poly(0,t)
for test in (C,B,C+B,C-B):
    indices = list(s.Matrix((test**4).T.tolist()).rref()[1])
    if len(indices)!=12:
        continue
    c0,b0 = s.Matrix(C[indices].tolist()),s.Matrix(B[indices].tolist())
    def determinant(i):
        return (c0+i*b0).applyfunc(lambda a:a**4).det(method='domain-ge')
    p = s.Poly(0,t)
    basis_term = s.Poly(1,t)
    values = [determinant(i) for i in range(49)]
    for i in range(49):
        p += basis_term.mul_ground(values[0]//factorial(i))
        assert values[0]%factorial(i)==0
        basis_term *= s.Poly(t-i,t)
        values = [y-x for x,y in zip(values,values[1:])]
    assert p.eval(-1)==determinant(-1)
    common = s.gcd(common,p)
    minors.append([' '.join(map(str,np.flatnonzero(mask)[indices])),p.degree(),
                   str(s.factor(common.as_expr())),common.count_roots(-s.oo,s.oo)])
    if minors[-1][-1]==0:
        break
print('minors',minors)
assert minors[-1][-1]==0 and rank(B**4)==12
save(out,'minors','archive_rows degree gcd real_roots',minors)

# Exact decomposition of V(exp(-theta E)x) as a Laurent polynomial.
# Each monomial in x is represented by its sorted tuple of indices.
from itertools import combinations_with_replacement
coeff = Counter()
parts = [I+E**2,(-E**2+s.I*E)/2,(-E**2-s.I*E)/2]
for row in range(12):
    entries = [j for j in range(12) if any(m[row,j]!=0 for m in parts)]
    for indices in combinations_with_replacement(entries,4):
        scale = s.Integer(6)
        for count in Counter(indices).values():
            scale /= factorial(count)
        terms = {0:scale}
        for j in indices:
            new = Counter()
            for degree,val in terms.items():
                for h,m in zip([0,1,-1],parts):
                    new[degree+h] += val*m[row,j]
            terms = new
        for h,val in terms.items():
            coeff[h,indices] += val
spectrum = []
for h in range(-4,5):
    terms = [s.expand_complex(val).expand() for (n,key),val in coeff.items() if n==h]
    spectrum.append([h,sum(t!=0 for t in terms)])
print('harmonic support',spectrum)
assert [h for h,count in spectrum if count]==list(range(-3,4))
for key in {key for n,key in coeff}:
    initial = sum(coeff[h,key] for h in range(-4,5))
    assert initial.expand()==(s.Rational(1,4) if len(set(key))==1 else 0)
save(out,'harmonics','angular_frequency nonzero_monomials',spectrum)

# Check which symmetries leave the signed preparation unchanged.
ops = []
def unoriented(v):
    a = tuple(v)
    return min(a,tuple(-i for i in v))


catalogue = Counter((k,unoriented(v)) for k,v in zip(labels,W))
for i,r in enumerate(read(357,'parity')):
    p = list(map(int,r['permutation'].split()))
    if seed.extract(p,[0])!=seed:
        continue
    sign = int(r['event_sign'])
    assert E.extract(p,p)==sign*E and F.extract(p,p)==F
    a = s.Matrix(4,4,[s.sympify(t) for t in r['action'].split()])
    assert a*U0==U0*a
    assert a.T*J0*a==J0 and all(t.is_Integer for t in a)
    g = np.array(a,int)
    assert all(unoriented(t)==unoriented(X[j]) for t,j in zip(X@g.T,p))
    assert Counter((k,unoriented(v)) for k,v in zip(labels,W@g.T))==catalogue
    ops.append([i,sign,1])
print('symmetries',Counter(r[1] for r in ops))
save(out,'symmetry','action E_sign F_sign',ops)
assert Counter(r[1] for r in ops)=={1:6,-1:6}

# For V(theta,x) = sum (M(theta)x)^4/4 test d_theta V + d_x V.E x.
# At theta zero M=I. Add a free interpolation term which vanishes on the archive.
defect = []
for zname,z in [('witness',v),('common',ones),('hidden',hidden),('pair',h1+2*h2),
                ('asymmetric',s.Matrix([1,2]+[0]*10))]:
    for kind,derivative in [('frozen',s.zeros(12)),('clock',F/s.sqrt(18)),
                            ('reversed',-F/s.sqrt(18)),('target',-E)]:
        value = s.simplify(z.applyfunc(lambda y:y**3).dot((derivative+E)*z))
        defect.append([zname,kind,str(value)])
        if kind=='target':
            assert value==0
        if zname=='hidden' and kind!='target':
            assert value==-64*s.sqrt(3)
print('defects',defect)
save(out,'defect','state rule residual',defect)
poly = s.Symbol('a')
base = (poly**4-poly**2)/12
flat = base+poly**2*(poly**2-1)*(poly**2-4)/36
assert all(flat.subs(poly,k)==base.subs(poly,k) for k in range(-2,3))
assert s.diff(flat,poly).subs(poly,1)==0
