"""Revised Phase 354. Exact carrier, quadratic, Lie bracket and orbit tests."""
from pathlib import Path
from itertools import combinations
import csv
import numpy as np
from sympy import (Matrix, eye, zeros, diag, sqrt, symbols, expand, simplify,
                   linear_eq_to_matrix, LeviCivita)
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase354'
out.mkdir(exist_ok=True)
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
with (out.parent/'phase353'/'axes.csv').open() as f:
    axes = list(csv.DictReader(f))
T = [Matrix(4,4,list(map(int,row['quaternion_matrix'].split()))) for row in axes]
V = Matrix.hstack(*(Matrix(list(map(int,row['missing_W_vector'].split()))) for row in axes))
U = X.T*X*J
M = -J*U
C = U/sqrt(18)
O = X*J*X.T
I = eye(4)
z = Matrix(symbols('z:4',real=True))


def flat(x):
    return x.reshape(len(x),1)


def pack(a):
    return ' '.join(map(str,a))


def comm(x,y):
    return x*y-y*x


def zero(a):
    return all(expand(t)==0 for t in a)


def span(mats):
    return Matrix.hstack(*(flat(x) for x in mats))


def quad(B):
    return expand((z.T*B*z)[0])


assert C*C==-I and M.is_positive_definite
for i,t in enumerate(T):
    assert -2*t==X.T*diag(*V[:,i])*X*J
    assert t*t==-I and t*T[(i+1)%3]==T[(i+2)%3] and comm(t,C)==zeros(4)
    assert t.T*M+M*t==zeros(4)
r = quad(M)
frame = Matrix.hstack(*(t*z for t in T))
assert zero(frame.T*M*frame-r*eye(3))
q = [expand(x) for x in frame.T*M*C*z]
assert zero(frame*Matrix(q)-r*C*z) and expand(sum(x*x for x in q)-r*r)==0
forms = [M]+[-M*t*C for t in T]
assert [quad(b) for b in forms]==[r]+q
assert all(C.T*b+b*C==zeros(4) for b in forms)
Y = X*J
assert span([Y.row(i).T*Y.row(i) for i in range(12)]).rank()==10
assert Y.T*Y==M and all(-2*sqrt(18)*b==Y.T*diag(*V[:,i])*Y*18
                           for i,b in enumerate(forms[1:]))
basis = [eye(4)[:,i]*eye(4)[j,:]+eye(4)[:,j]*eye(4)[i,:]
         for i in range(4) for j in range(i,4)]
assert span([C.T*b+b*C for b in basis]).rank()==6 and span(forms).rank()==4
jac = Matrix([r]+q).jacobian(z)
assert zero(jac*C*z)
save(out,'quadratics','label symmetric_form_row_major',
     [[name,pack(b)] for name,b in zip(['r','q1','q2','q3'],forms)])

# Derive auxiliary right structures rather than specifying boosts.
Y0 = Matrix(4,4,symbols('a:16'))
eq = [s for t in T for s in comm(t,Y0)]+list(C*Y0+Y0*C)
sol = linear_eq_to_matrix(eq,list(Y0))[0].nullspace()
assert len(sol)==2
A = sol[0].reshape(4,4)
B = C*A
for t in [A,B,C]:
    assert t*t==-I and t.T*M+M*t==zeros(4) and all(t*x==x*t for x in T)
assert A*B==C
L = [t/2 for t in T]
E = C/2
K = [t*A/2 for t in T]
P = [t*B/2 for t in T]
gens = L+[E]+K+P
names = 'L1 L2 L3 E K1 K2 K3 P1 P2 P3'.split()
assert span(gens).rank()==10 and all(g.T*J+J*g==zeros(4) for g in gens)
assert all(comm(E,k)==p and comm(E,p)==-k for k,p in zip(K,P))
# Independent five-vector realization in signature +++--.
eta = diag(1,1,1,-1,-1)
def plane(i,j):
    a = zeros(5)
    a[j,i] = 1
    a[i,j] = -eta[i,i]*eta[j,j]
    return a


rep = [plane((i+1)%3,(i+2)%3) for i in range(3)]+[plane(3,4)]
rep += [plane(i,j) for j in [3,4] for i in range(3)]
assert all(g.T*eta+eta*g==zeros(5) for g in rep)
assert span(rep).rank()==10
# Exploratory: recover the vector representation inside carrier endomorphisms.
gamma = [t*C for t in T]+[B,-A]
assert all(g.trace()==0 and g.T*J==J*g for g in gamma)
assert all(u*v+v*u==2*eta[i,j]*I for i,u in enumerate(gamma) for j,v in enumerate(gamma))
assert all(span([comm(t,g) for g in gamma])==span(gamma)*h for t,h in zip(gens,rep))
assert all(quad(J*g)==0 for g in gamma)
save(out,'vector','axis matrix4',[[i,pack(g)] for i,g in enumerate(gamma)])
dyads = [X.row(i).T*X.row(i)*J for i in range(12)]
events = []
for i,j in combinations(range(12),2):
    S = dyads[i]*dyads[j]+dyads[j]*dyads[i]
    S -= S.trace()*I/4
    norm = (S*S).trace()/4
    assert 4*norm==O[i,j]**4 and S*S==norm*I
    assert bool(any(S))==bool(O[i,j])
    events.append(S)
assert span(events).rank()==5 and span(events+gamma).rank()==5
save(out,'pair_vectors','i j norm_squared traceless_matrix',
     [[i,j,(s*s).trace()/4,pack(s)] for (i,j),s in zip(combinations(range(12),2),events)])
save(out,'generators','name carrier4_row_major vector5_row_major',
     [[n,pack(g),pack(h)] for n,g,h in zip(names,gens,rep)])
mat = span(rep)
inverse = (mat.T*mat).inv()*mat.T
rows = []
for i,j in combinations(range(10),2):
    rhs = flat(comm(rep[i],rep[j]))
    c = inverse*rhs
    assert mat*c==rhs and span(gens)*c==flat(comm(gens[i],gens[j]))
    rows.append([names[i],names[j],*c])
save(out,'brackets','left right '+' '.join(names),rows)
# General rotation-vector triple. There are exactly three independent intertwiners.
a,b,c = symbols('a b c',real=True)
D = [a*l+b*k+c*p for l,k,p in zip(L,K,P)]
assert zero(comm(D[0],D[1])-(a*a-b*b-c*c)*L[2]-2*a*b*K[2]-2*a*c*P[2])
coefs = symbols('u:30')
vectors = [sum((coefs[10*i+j]*t for j,t in enumerate(rep)),zeros(5)) for i in range(3)]
equations = [x for i in range(3) for j in range(3) for x in
             comm(rep[i],vectors[j])-sum((LeviCivita(i,j,k)*vectors[k] for k in range(3)),zeros(5))]
assert linear_eq_to_matrix(equations,coefs)[0].rank()==27

# Lorentz variations of the measured quadratics, contrasted with canonical maps.
def variation(g):
    return [g.T*f+f*g for f in forms]


boosts = [-t*C/2 for t in T]
for i,h in enumerate(boosts):
    assert variation(h)==[forms[i+1]]+[int(i==j)*M for j in range(3)]
    assert h.T*J+J*h!=zeros(4)
def leakage(g):
    d = variation(g)
    return Matrix.vstack(*(C.T*f+f*C for f in d))


assert span([leakage(g) for g in gens]).rank()==6
assert all(zero(leakage(g)) for g in L+[E])
# Stabiliser of a nonzero spinor versus the five-vector negative unit orbit.
base = eye(4)[:,0]
stab = span([g*base for g in gens]).nullspace()
assert len(stab)==6
fixed = Matrix.vstack(*[(span(rep)*v).reshape(5,5) for v in stab]).nullspace()
assert not fixed
assert span([comm(g,E) for g in gens]).rank()==6
assert span([comm(g,gamma[-1]) for g in gens]).rank()==4
assert span([comm(g,gamma[-1]+gamma[0]) for g in gens]).rank()==4
assert all(zero(comm(E,g)) for g in gamma[:3])
origin = eye(5)[:,4]
tangent = Matrix.hstack(*(g*origin for g in rep[7:]+[rep[3]]))
assert tangent.T*eta*tangent==diag(1,1,1,-1)
assert all(g*origin==zeros(5,1) for g in rep[:3]+rep[4:7])
assert jac.subs(dict(zip(z,base))).rank()==3
# Exact canonical response support. No thresholds or propagation cutoff.
responses = []
for i,j in combinations(range(12),2):
    u,v = O[i,j],(O**2)[i,j]
    responses.append([i,j,u,v,'initial' if u else 'immediate' if v else 'silent'])
save(out,'support','i j initial derivative response',responses)
assert [sum(row[-1]==s for row in responses) for s in ['initial','immediate','silent']]==[36,24,6]
print('support',[(s,sum(row[-1]==s for row in responses)) for s in ['initial','immediate','silent']])
print('generators',len(gens),'brackets',len(rows),'spinor stabiliser',len(stab),'fixed vectors',len(fixed))
