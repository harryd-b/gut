"""Exact homology tests. All state dependent calculations below are controls."""
import csv
from itertools import combinations, product
from pathlib import Path
import numpy as np
from sympy import Matrix, eye, zeros, diag, Rational
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase351'
out.mkdir(exist_ok=True)


def catalogue(letter):
    with np.load(out.parent/'phase125'/(letter+'max.npz')) as d:
        x = d['readings'][d['blocks']==0].astype(int)
        return Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist()), Matrix(d['omega'].astype(int).tolist())


X,J = catalogue('A')
O = X*J*X.T
assert X.shape==(12,4) and X.rank()==O.rank()==4 and O**3==-18*O
a = Matrix([-1,1,1]+[0]*9)
assert X.T*a==zeros(4,1)
actions = []
with (out.parent/'phase310'/'actions.csv').open() as f:
    for row in csv.DictReader(f):
        if row['surface']!='A':
            continue
        g = Matrix(4,4,list(map(int,row['matrix'].split())))
        Y = X*g.T
        R = Matrix(12,12,lambda i,j:int(Y.row(i)==X.row(j))-int(Y.row(i)==-X.row(j)))
        assert R*X==Y and R*R.T==eye(12) and R*O*R.T==O
        actions.append(R)
assert len(set(tuple(r) for r in actions))==48


def canonical(v):
    return tuple(v if next(x for x in v if x)<0 else -v)


orbit = {canonical(r.T*a) for r in actions}
triples = set()
for i,j,k in combinations(range(12),3):
    for b,c in product([-1,1],repeat=2):
        v = -eye(12)[:,i]+b*eye(12)[:,j]+c*eye(12)[:,k]
        if X.T*v==zeros(4,1):
            triples.add(tuple(v))

M = Matrix.hstack(*map(Matrix,sorted(triples-orbit)))
assert len(triples)==16 and M.rank()==8
assert orbit<=triples and len(orbit)==8
N = Matrix.hstack(a,*map(Matrix,sorted(orbit-{tuple(a)})))
assert N.rank()==8 and X.T*N==zeros(4,8)
Pnull = eye(12)+O**2/18
assert N*N.T+M*M.T==6*Pnull
save(out,'triples','orbit_size '+' '.join('v'+str(i) for i in range(12)),
     [[len({canonical(r.T*Matrix(t)) for r in actions}),*t] for t in sorted(triples)])
S = eye(12)[::-1,:]
S[0,11] = -1
L = eye(4)+eye(4)[:,0]*eye(4)[:,0].T*J
Y = S*X*L.T
assert L.T*J*L==J and Y*J*Y.T==S*O*S.T and Y.T*S*N==zeros(4,8)
save(out,'basis','frame site x0 x1 x2 x3 n0 n1 n2 n3 n4 n5 n6 n7',
     [[label,i,*x.row(i),*n.row(i)] for label,x,n in [('original',X,N),('changed',Y,S*N)]
      for i in range(12)])
save(out,'orbit','action direction sign signed_permutation_one_based',
     [[k,next(j for j in range(8) if canonical(r.T*a)==tuple(N[:,j])),
       int(tuple(r.T*a)==canonical(r.T*a))*2-1,' '.join(map(str,r*Matrix(range(1,13))))]
      for k,r in enumerate(actions)])

# Controls. The canonical coordinate order is q0,p0,q1,p1,...
pair = Matrix([[0,1],[-1,0]])
assert J==diag(pair,pair)
C = X*J
H = C.T*C
edges = [(i,j) for i,j in combinations(range(12),2) if O[i,j]]
E = zeros(12,2*len(edges))
for k,(i,j) in enumerate(edges):
    E[i,2*k],E[j,2*k+1] = 1,O[i,j]
T = zeros(12,24)
for i in range(12):
    T[i,2*i] = 1
models = [
    ('carrier',C,H), ('edges',E,eye(E.cols)),
    ('carrier_plus_spectators',C.row_join(T),diag(H,eye(24))),
    ('anisotropic',C,H+diag(1,0,0,0)),
    ('blind',C.row_join(T[:,6:8]),diag(H,eye(2))),
    ('mixed',(3*C/5).row_join(4*E/5),diag(H,eye(E.cols)))]
summary, entries, nulls, spectra = [],[],[],[]
for name,F,h in models:
    W = diag(*([pair]*(F.cols//2)))
    assert F*W*F.T==O and h[:4,:4].is_positive_definite
    if h.rows>4:
        assert h==diag(h[:4,:4],eye(h.rows-4))
    shifts = W*F.T

    def cost(v):
        delta = shifts*v
        return (delta.T*h*delta)[0]

    unit = [eye(12)[:,i] for i in range(12)]
    d = list(map(cost,unit))
    D = diag(*d)
    for i,j in combinations(range(12),2):
        D[i,j] = D[j,i] = (cost(unit[i]+unit[j])-d[i]-d[j])/2
    B = -D
    def derivative(f,sense):
        return sense*f*W*h*W*f.T

    assert derivative(F,1)==B==B.T and derivative(F,-1)==-B
    assert F*W*h*W*(-F.T)==D
    assert derivative(S*F,1)==S*B*S.T
    assert sum(cost(Matrix(t)) for t in triples)==6*(Pnull*D).trace()
    BN = B*N
    restricted = N.T*BN
    descent = BN==zeros(12,8)
    assert descent==(restricted==zeros(8))==(D.rank()==4)
    for j in range(8):
        assert cost(N[:,j])==-restricted[j,j]
        nulls.append([name,j,-restricted[j,j],*BN[:,j],*restricted[:,j]])
    for val,mult in D.eigenvals().items():
        assert val.is_nonnegative
        spectra.append([name,val,mult])
    invariant = all(r*D*r.T==D for r in actions)
    scale = d[0]/6
    prediction = scale*O**2
    misses = 0
    for i,j in product(range(12),repeat=2):
        slope = O[i,j]*B[i,j]/d[i]
        target = O[i,j]*prediction[i,j]/d[0]
        if O[i,j] and slope!=target:
            misses += 1
        entries.append([name,i,j,O[i,j],cost(unit[i]+unit[j]),B[i,j],prediction[i,j],slope,target])
    if descent and invariant:
        assert B==prediction and misses==0
    if name=='mixed':
        assert D==(-9*O**2+96*eye(12))/25 and invariant
    ratio = cost(a)/d[0]
    if name=='blind':
        assert ratio==0 and not descent
    summary.append([name,D.rank(),d[0],ratio,BN.rank(),restricted.rank(),descent,
                    invariant,scale,B==prediction,misses])
    print(*summary[-1])
with (out.parent/'phase350'/'null.csv').open() as f:
    old = list(csv.DictReader(f))
assert len(old)==3
for row,prev,ratio in zip(summary,old,[0,3,Rational(3,7)]):
    assert row[:4]==[prev['model'],int(prev['rank']),int(prev['single_cost']),ratio]
    assert row[2]*ratio==int(prev['null_cost'])
save(out,'controls','model rank single first_ratio BN_rank restricted_rank descends invariant c full_match missed_of_72',summary)
save(out,'response','model i j O sum_cost B prediction slope target',entries)
save(out,'null','model j cost '+' '.join('BN'+str(i) for i in range(12))+' '+
     ' '.join('NtBN'+str(i) for i in range(8)),nulls)
save(out,'spectrum','model eigenvalue multiplicity',spectra)
Z,K = catalogue('B')
assert Z.rows==5 and Z.rank()==4
v = Z.T.nullspace()[0]
bound = (np.sqrt(1.717285)-np.sqrt(.486559))**2
assert .37566 < bound < .37567
print('decagon',list(v), 'hypothetical bound', bound)
save(out,'decagon','site x0 x1 x2 x3 null',[[i,*Z.row(i),v[i]] for i in range(5)])
