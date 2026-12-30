"""Revised Phase 357. Exact moving-frame, parity and vertex tests."""
from pathlib import Path
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter
import csv
import numpy as np
from sympy import (Matrix, eye, zeros, diag, I, Rational, sqrt, sympify, expand,
                   kronecker_product as kron, simplify)
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase357'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def mat(s):
    return Matrix(4,4,[sympify(t) for t in s.split()])


def comm(a,b):
    return a*b-b*a


def zero(m):
    return all(expand(t)==0 for t in m)


def pack(m):
    return ' '.join(map(str,m))


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
D = [mat(r['carrier4_row_major']) for r in read(354,'generators')]
L,E,K,P = D[:3],D[3],D[4:7],D[7:]
A,B = [mat(r['matrix4']) for r in read(354,'vector')][-2:]
U = X.T*X*J
M = -J*U
C = 2*E
one = eye(4)
chi = -I*B
p,m = (one+chi)/2,(one-chi)/2
assert C==U/sqrt(18) and M.is_positive_definite
assert p*p==p and m*m==m and p*m==zeros(4) and p.conjugate()==m
assert p.H*M==M*p and C.T*M+M*C==zeros(4)
assert C*B==-B*C and comm(E,B)==-A
assert all(K[i]==-L[i]*B for i in range(3))

# Transport along the compact orbit. c,s are rational half-angle coordinates.
transport = []
for a,b,d in [(1,0,1),(4,3,5),(4,-3,5),(0,1,1),(-1,0,1)]:
    c,s = Rational(a,d),Rational(b,d)
    g = c*one+s*C
    z = (g*B*(c*one-s*C)).applyfunc(expand)
    moving = (one-I*z)/2
    assert zero(g.T*M*g-M) and zero(moving*g-g*p)
    assert z==(c*c-s*s)*B-2*c*s*A
    assert zero(-comm(comm(E,z),z)/4-E)
    fixed = expand((p*moving).trace()/2)
    assert fixed==c*c
    transport.append([c,s,fixed,expand((m*moving).trace()/2),expand((moving*moving).trace()/2)])
save(out,'transport','cos_half sin_half fixed_same fixed_opposite moving_same',transport)
# Projected connection curvature dPi wedge dPi at B in two spatial directions.
curvature = []
for i,j in combinations(range(3),2):
    d1,d2 = comm(P[i],p),comm(P[j],p)
    F = comm(d1,d2)
    assert F==-comm(P[i],P[j]) and F*p==p*F
    assert (p*F).rank()==(m*F).rank()==2
    curvature.append([i,j,pack(F),(p*F*F).trace(),(m*F*F).trace()])
save(out,'curvature','i j full_curvature trace_plus_square trace_minus_square',curvature)

# Clifford operators in the stabiliser frame. Local future direction is C.
gamma = [C]+[-2*t for t in P]
for i,g in enumerate(gamma):
    assert g*g==(-1 if i==0 else 1)*one and g*chi==-chi*g
    assert all(g*h==-h*g for h in gamma[:i])
    assert g.T*M==(-1 if i==0 else 1)*M*g
for sign in [1,-1]:
    f = (one+sign*I*C)/2
    assert zero(f*f-f) and zero(f.H*M-M*f)
    for proj in (p,m):
        assert zero(proj*f*proj-proj/2) and zero(f*proj*f-f/2)
null = []
for n in [Matrix([1,0,0]),Matrix([0,1,0]),Matrix([0,0,1]),Matrix([2,-3,6])/7]:
    gn = sum((x*g for x,g in zip(n,gamma[1:])),zeros(4))
    h = -2*I*sum((x*g for x,g in zip(n,L)),zeros(4))
    alpha = C*gn
    assert alpha==h*chi and alpha**2==one
    for sign in [1,-1]:
        k = (one+sign*alpha)/2
        assert zero((C+sign*gn)*k)
        assert k.rank()==2 and (p*k).rank()==(m*k).rank()==1
        assert zero(h*k-sign*chi*k)
        null.append([pack(n),sign,k.rank(),(p*k).rank(),(m*k).rank()])
save(out,'null','direction spatial_sign kernel plus minus',null)

# At fixed B, use the action on the tangent gamma matrices to test spatial parity.
assert all(C*l==l*C for l in L) and all(C*g==-g*C for g in K+P)
assert not all(t.is_integer for t in C)
perms,rows = [],[]
for row in read(355,'signs'):
    g = mat(row['action'])
    h = g.inv()
    sign = int(row['event_sign'])
    assert g*B*h==sign*B and g*C*h==C and g.T*M*g==M
    assert g.T*J*g==J
    rotation = Matrix(3,3,lambda i,j:-(L[i]*g*L[j]*h).trace())
    assert rotation.T*rotation==eye(3) and rotation.det()==1
    R = sign*rotation
    for j in range(3):
        for triple in [K,P]:
            assert g*triple[j]*h==sum((R[i,j]*triple[i] for i in range(3)),zeros(4))
    perm = tuple(next(j for j in range(12) if g*X.row(i).T in
                      [X.row(j).T,-X.row(j).T]) for i in range(12))
    perms.append((perm,sign))
    rows.append([pack(g),pack(perm),sign,R.det(),pack(R)])
assert Counter(r[3] for r in rows)=={-1:24,1:24}
save(out,'parity','action permutation event_sign tangent_det tangent_matrix',rows)

# Site weight controls. Separate symmetries of the marks and the weighted generator.
groups = [tuple(map(int,r['sites'].split())) for r in read(353,'axes')]
def columns(a):
    return Matrix.hstack(*(t.reshape(16,1) for t in a))


dyads = [X.row(i).T*X.row(i)*J for i in range(12)]
generator_basis = columns(D)
components = (generator_basis.T*generator_basis).inv()*generator_basis.T*columns(dyads)
assert generator_basis*components==columns(dyads)
ell,boost,shift = components[:3,:],components[4:7,:],components[7:,:]
odd = [(ell.T*v+v.T*ell)/2 for v in [boost,shift]]
assert Matrix.hstack(*(t.reshape(144,1) for t in odd)).rank()==2
for perm,sign in perms:
    for form in odd:
        assert form[list(perm),list(perm)]==sign*form
save(out,'odd','site_i site_j rotation_boost rotation_shift',
     [[i,j,odd[0][i,j],odd[1][i,j]] for i in range(12) for j in range(12)])
for i,j in combinations_with_replacement(range(12),2):
    pair = dyads[i]*dyads[j]+dyads[j]*dyads[i]
    assert -(B*pair).trace()/4==odd[0][i,j]
    assert -(A*pair).trace()/4==-odd[1][i,j]
weights = []
twists = []
for name,w in [('equal',[1]*12),('single',[2]+[1]*11),('distinct',list(range(1,13)))]+[
        ('quartets'+''.join(map(str,a)),[next(a[j] for j,t in enumerate(groups) if i in t)
                                         for i in range(12)]) for a in permutations([1,2,3])]:
    Z = X.T*diag(*w)*X*J
    cvec = components*Matrix(w)
    rb,rs = [(Matrix(w).T*t*Matrix(w))[0] for t in odd]
    zb,za = [-(t*Z*Z).trace()/4 for t in (B,A)]
    event = Z*Z-(Z*Z).trace()*one/4
    norm = (event*event).trace()/4
    assert norm>=0 and event*event==norm*one
    twists.append([name,rb,rs,zb,za,norm,pack(cvec)])
    assert (-J*Z).is_positive_definite and Z.T*J+J*Z==zeros(4)
    surviving = [s for perm,s in perms if all(w[i]==w[perm[i]] for i in range(12))]
    dynamic = [row[2] for row in rows if comm(mat(row[0]),Z)==zeros(4)]
    if name.startswith('quartets'):
        assert Z==2*U and -1 not in surviving
    assert (chi*Z).trace()==0
    # Cayley drift is an exact real symplectic evolution control.
    h = (one-Z/100).inv()*(one+Z/100)
    assert h.T*J*h==J
    gains = [simplify((M.inv()*a.H*h.T*M*h*a).trace()/2) for a in [p,m]]
    assert gains[0]==gains[1]
    weights.append([name,pack(w),len(surviving),surviving.count(-1),len(dynamic),
                    dynamic.count(-1),int(comm(Z,C)==zeros(4)),*gains])
save(out,'weights','pattern weights mark_count mark_odd drift_count drift_odd commutes_C gain_plus gain_minus',weights)
save(out,'twists','pattern rotation_boost rotation_shift B_component A_component norm_squared generator_coordinates',twists)
# Count homogeneous sign-covariant scalar polynomials by tracing site permutations.
counts = []
for degree in range(5):
    total = sum(sign*sum(tuple(sorted(perm[i] for i in indices))==indices
                        for indices in combinations_with_replacement(range(12),degree))
                for perm,sign in perms)
    assert total%48==0
    counts.append([degree,total//48])
save(out,'orientation','degree sign_multiplicity',counts)
print('orientation',counts,'weights',[r[2:7] for r in weights],flush=True)
assert counts[0:3]==[[0,0],[1,0],[2,2]]

# Intertwiner equations [g,F_mu]=sum_nu R(g)_{nu,mu} F_nu.
equations = []
for j,g in enumerate(L+K):
    R = zeros(4)
    if j<3:
        R[(j+1)%3+1,(j+2)%3+1]=-1
        R[(j+2)%3+1,(j+1)%3+1]=1
    else:
        R[j-2,0]=R[0,j-2]=1
    eq = kron(one,kron(g,one)-kron(one,g.T))-kron(R.T,eye(16))
    equations.append(eq)
system = Matrix.vstack(*equations)
basis = Matrix.hstack(*(Matrix.vstack(*[(g*t).reshape(16,1) for g in gamma]) for t in (p,m)))
assert system.rank()==62 and zero(system*basis) and basis.rank()==2
# Equal-flux diagnostic, not cross sections. Normalise a common time-like source.
rates = []
for a,b in [(1,1),(1,0),(0,1),(2,1),(1,2),(1,-1)]:
    vertex = C*(a*p+b*m)
    gain = vertex.H*M*vertex
    assert zero(gain-M*(a*a*p+b*b*m))
    assert zero(C*vertex*C.inv()-C*(b*p+a*m))
    rates.append([a,b,a*a,b*b,Rational(a*a-b*b,a*a+b*b)])
save(out,'vertices','plus minus plus_strength minus_strength contrast',rates)
print('Lorentz vertex dimension',64-system.rank(),'null tests',len(null),'parities',Counter(r[3] for r in rows))
