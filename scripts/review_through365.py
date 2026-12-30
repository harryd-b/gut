"""Representation audit at the Phase 365 snapshot. No phase solver imports."""
import csv
import io
import re
import subprocess
from collections import Counter
from itertools import product, combinations_with_replacement
from pathlib import Path
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'reviews'/'through365'
OUT.mkdir(exist_ok=True)
REV = '8baa99e2662870412d219760fcd0cd55ece412f3'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def rows(path):
    return list(csv.DictReader(io.StringIO(git('show',REV+':'+path).decode('utf-8-sig'))))


def save(file, header, data):
    with (OUT/file).open('w',newline='',encoding='utf8') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(data)


paths = git('ls-tree','-r','--name-only',REV).decode().splitlines()
old = rows('reviews/through340/coverage.csv')
coverage = []
for i in range(1,366):
    linked = [p for p in paths if re.match(r'^(phases|scripts|data)/phase'+str(i)+r'(?!\d)',p)]
    docs = [p for p in linked if p.startswith('phases/') and p.endswith('.md')]
    status = old[i-1]['source'] if i<=340 else 'tracked'
    if i<=340:
        assert int(old[i-1]['documents'])==len(docs)
    if 220<=i<=234:
        status = 'saved report outside Git: '+status.split()[-1]
    coverage.append([i,status,len(docs),sum(p.startswith('scripts/') for p in linked),
                     sum(p.startswith('data/') for p in linked),' | '.join(docs)])
save('coverage.csv','phase source documents scripts data_files paths',coverage)
print('tree / numbered docs / represented slots',len(paths),sum(t[2] for t in coverage),
      sum(t[2]>0 for t in coverage))
print('missing',[t[0] for t in coverage if not t[2]])

with np.load(io.BytesIO(git('show',REV+':data/phase125/Amax.npz'))) as d:
    records = d['readings'].astype(int)
    block = d['blocks']
    short = records[block==0]
    X = short[np.argsort(short%2@[8,4,2,1])]
    J = d['omega'].astype(int)
labels = X%2@[8,4,2,1]
assert set(range(16))-set(labels)=={0,6,9,15}
assert np.array_equal(J@J,-np.eye(4))
O = X@J@X.T
A = O**2
assert np.array_equal(A,(X%2)@J@(X%2).T%2)
L = 6*np.eye(12,dtype=int)-A
Y = X@J
U = X.T@Y
N = -O@O
assert np.array_equal(N@N,18*N) and np.array_equal(N@Y,18*Y)
assert np.array_equal(O@Y,Y@U) and np.array_equal(U@U,-18*np.eye(4))
assert np.array_equal(Y@J@Y.T,O)
I = np.eye(12,dtype=int)
P = {}
for k in (0,4,6,8):
    p = s.eye(12)
    for j in (0,4,6,8):
        if j!=k:
            p = p*s.Matrix(L-j*I)/(k-j)
    assert p*p==p
    P[k] = p
assert sum(P.values(),s.zeros(12))==s.eye(12)

# Independently enumerate graph sign modes and check against archived site order.
catalogue = np.array([[1 if a=='+' else -1 for a in r['pattern']]
                      for r in rows('data/phase329/signs.csv')],int).T
patterns = []
tests = []
v = np.array([3,3,-1,3,1,-3,1,-1,-3,1,-3,-1],int)
for tail in product([1,-1],repeat=11):
    d = np.array((1,)+tail,int)
    if np.array_equal(L@d,(L@d)[0]*d):
        patterns.append(tuple(d))
    # d changes shortest representatives while the unsigned graph stays fixed.
    y = d[:,None]*Y
    leakage = (18*I-d[:,None]*N*d[None,:])@L@y
    miss = (18*I-d[:,None]*N*d[None,:])@v
    tests.append([''.join('+' if t==1 else '-' for t in d),int((leakage**2).sum()),
                  int(miss@miss)])
assert set(patterns)==set(map(tuple,catalogue.T))
save('orientations.csv','signs squared_leakage_times_324 squared_witness_miss_times_324',tests)
print('sign cases / zeros / minima',len(tests),[(sum(t[i]==0 for t in tests),min(t[i] for t in tests)) for i in [1,2]])
print('archived signs',tests[0])
assert min(r[1] for r in tests)==5184 and min(r[2] for r in tests)==5184
S = catalogue[:,1:]
seed = S[:,0]
assert np.array_equal(S[:,:3].sum(axis=1),v)
assert np.array_equal(S@np.sign(S.T@seed),4*seed)
assert np.array_equal(L@S,8*S)
assert np.all(abs(S[:,1:].T@seed)==4)
rank = lambda m:int(s.Matrix(m).rank())
cubes = np.column_stack([np.prod(Y[:,t],axis=1) for t in combinations_with_replacement(range(4),3)])
squares = np.column_stack([np.prod(Y[:,t],axis=1) for t in combinations_with_replacement(range(4),2)])
# Distinguish the full aligned product tangent (uniform plus balanced) from
# the single aligned seed and the full signed linear carrier.
spaces = [('signed',Y),('square_span',squares),('balanced',S),('factor_tangent',catalogue),
          ('one_seed',seed[:,None]),('signed_cubes',cubes)]
tests = []
for name,M in spaces:
    b = s.Matrix(M).columnspace()
    span = s.Matrix.hstack(*b)
    cube_span = s.Matrix.hstack(*[b[i].multiply_elementwise(b[j]).multiply_elementwise(b[k])
                                  for i,j,k in combinations_with_replacement(range(len(b)),3)])
    r = [name,len(b),*[rank(p*span) for p in P.values()],
         rank(span.row_join(s.Matrix(L)*span)),rank(span.row_join(cube_span)),
         rank(span.row_join(s.Matrix(v))),rank(span.row_join(s.Matrix(v**3)))]
    tests.append(r)
    print(r)
save('spaces.csv','space rank C W H R with_L with_all_cubes with_v with_v_cube',tests)
print('overlap signed with balanced, product',
      *[4+rank(m)-rank(np.column_stack([m,Y])) for m in [S,catalogue]])
print('v cube norms',[(p*s.Matrix(v**3)).norm()**2 for p in P.values()])
triple = S[:,0]*S[:,1]*S[:,2]
assert np.array_equal(v**3,7*v+6*triple)
assert [int((p*s.Matrix(triple)).dot(p*s.Matrix(triple))) for p in P.values()]==[0,8,0,4]
assert [int((p*s.Matrix(v**3)).dot(p*s.Matrix(v**3))) for p in P.values()]==[0,288,0,4092]
assert rank(np.column_stack([Y,catalogue]))==11
# The 358 field transported through Y uses O as a Poisson tensor.
z = s.Matrix(s.symbols('z:4'))
r = s.Matrix(Y)*z
assert s.expand(6*sum(t**4 for t in r)-r.dot(r)**2)==0
assert all(s.expand(t)==0 for t in s.Matrix(O)*(r.applyfunc(lambda y:y**3)-r.dot(r)*r/6))
# Squaring the signed readings removes their representative dependence.
# Compute the actual second derivative under the compact flow before
# comparing with graph propagation. The W component is static.
dr = s.Matrix(O)*r
sq = r.applyfunc(lambda z:z**2)
dsq = 2*r.multiply_elementwise(dr)
ddsq = 2*dr.applyfunc(lambda z:z**2)-36*sq
assert all(s.expand(t)==0 for t in P[4]*dsq)
assert all(s.expand(t)==0 for t in P[8]*(ddsq+72*sq))
assert all(s.expand(t)==0 for t in P[6]*sq)
assert any(s.expand(t)!=0 for t in P[4]*sq)
assert any(s.expand(t)!=0 for t in P[8]*sq)
# Explicit linear counterexample at identical starting displacement and speed.
q = Y[:,0]
p = O@q
same = []
for name,q0,p0,acc in [('signed',q,p,-18*q),('graph220',q,p,-L@q),
                       ('graph365',q,p,-(I+L)@q)]:
    leak = (18*I-N)@acc
    same.append([name,*[' '.join(map(str,vv)) for vv in (q0,p0,acc)],
                 str(s.Rational(int(leak@leak),324))])
print('common launch',same)
save('launch.csv','linear_model initial_position initial_velocity acceleration squared_normal_acceleration',same)
example = X[:,0]+X[:,1]
assert rank(np.column_stack([Y,example**3]))==5
assert rank(np.column_stack([Y,L@Y]))==8
# E on the single aligned branch, and 365 mean on its three-seed witness.
h1,h2 = [s.Matrix([s.Rational(a) for a in r['site_vector'].split()])
         for r in rows('data/phase352/basis.csv') if r['name'].startswith('H')]
T = (h1*h2.T-h2*h1.T)/(h1.norm()*h2.norm())
D = s.diag(*seed.tolist())
E = T+D*T*D
assert E*s.Matrix(seed)==s.zeros(12,1)
assert -s.Matrix(v**3).dot(E*s.Matrix(v))*s.Rational(3,8)==-6*s.sqrt(3)
assert sum((records%2==0).all(axis=1))==698
assert sum((records==0).all(axis=1))==50
print('static evidence',rows('data/phase333/cores.csv')[0])
print('337 final',[(r['preparation'],r['mass']) for r in rows('data/phase337/relaxation.csv')[-5:]])
