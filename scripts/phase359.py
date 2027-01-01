"""Revised Phase 359. Interval, representation and signed transfer checks."""
import csv
from pathlib import Path
from itertools import product

import numpy as np
from scipy.integrate import solve_ivp
from sympy import Matrix, I, eye, zeros, diag, sqrt, sympify, kronecker_product as kron
from phase161 import save
from phase206 import run as decode_all, decode, profile

out = Path(__file__).resolve().parents[1]/'data'/'phase359'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def mat(s):
    return Matrix(4,4,[sympify(t) for t in s.split()])


def zero(t):
    return all(x.expand()==0 for x in t)


def comm(a,b):
    return a*b-b*a


def asnum(t):
    return np.array(t.tolist(),complex)


# Re-run the archived decoder and independently dress profiles by a compact bump.
decode_all(out)
fresh = read(359,'modular')
old = read(206,'modular')
assert len(fresh)==len(old)==42
dec = []
for r,ref in zip(fresh,old):
    n,s,name = int(r['cells']),float(r['step']),r['profile']
    assert all(r[k]==ref[k] for k in ['cells','step','profile','jump'])
    y = np.linspace(-7,7,n)
    def dressed(x):
        return profile(x,name)+.7*profile(x,'neutral')
    q = decode(y,dressed(y-s)-dressed(y),s)
    dec.append([n,s,name,float(r['jump']),float(r['readout']),q,
                abs(float(r['readout'])-float(ref['readout']))])
assert max(row[6] for row in dec)<1e-10
assert max(abs(row[3]-row[i]) for row in dec for i in [4,5])<1e-8
save(out,'decoder','cells shift profile jump decoded dressed archive_error',dec)
print('decoder error',max(abs(row[3]-row[i]) for row in dec for i in [4,5]))

with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
D = [mat(r['carrier4_row_major']) for r in read(354,'generators')]
L,E,K,P = D[:3],D[3],D[4:7],D[7:]
B = mat(read(354,'vector')[-1]['matrix4'])
C = 2*E
Y = X*J
M = Y.T*Y
chi,beta = -I*B,I*C
one = eye(4)
assert zero(J-M*C/sqrt(18))
assert all(zero(t.T*J+J*t) for t in D)
assert B.T*J*B==-J and B.T*M*B==M
assert zero(B*beta+beta*B)
# Complex-linear commutant. The real system has the same ranks.
central = []
for name,ops in [('Lorentz',L+K),('Lorentz_chi',L+K+[B]),('all',D),('all_chi',D+[B])]:
    eq = Matrix.vstack(*(kron(g,one)-kron(one,g.T) for g in ops))
    solutions = [s.reshape(4,4) for s in eq.nullspace()]
    form_rank = Matrix.hstack(*[(t.T*J+J*t).reshape(16,1) for t in solutions]).rank()
    central.append([name,len(solutions),len(solutions)-form_rank])
assert [row[1:] for row in central]==[[2,0],[2,0],[1,0],[1,0]]
save(out,'charges','action commutant canonical',central)

# Independent two-real-copy charge. psi=a+i b; Q=-a^T J b.
R = Matrix([[0,1],[-1,0]])
F = kron(R,one)
omega = diag(J,J)
assert F.T*omega+omega*F==zeros(8)
assert all(comm(F,diag(g,g))==zeros(8) for g in D+[B])
assert -omega*F==zeros(4).row_join(-J).col_join(J.row_join(zeros(4)))
# Independent signed-sector comparison, with no claimed dynamical identification.
charge = kron(diag(1,-1),one)
swap = kron(Matrix([[0,1],[1,0]]),one)
assert swap*charge*swap==-charge
assert all(comm(charge,diag(g,g))==zeros(8) for g in D+[B])

direction = Matrix([2,-3,6])/7
alpha = -2*C*sum((a*t for a,t in zip(direction,P)),zeros(4))
hel = -2*I*sum((a*t for a,t in zip(direction,L)),zeros(4))
assert alpha==hel*chi and alpha**2==one and beta**2==one
assert alpha*beta==-beta*alpha
states = []
projectors = {}
for mass in [0,1]:
    energy = sqrt(1+mass**2)
    H = alpha+mass*beta
    assert H.H*M==M*H and zero(H**2-energy**2*one)
    for freq,s in product([1,-1],repeat=2):
        proj = ((one+freq*H/energy)*(one+s*hel)/4).applyfunc(lambda t:t.expand())
        assert zero(proj**2-proj) and zero(proj.H*M-M*proj) and proj.trace()==1
        assert zero(H*proj-freq*energy*proj)
        assert zero(proj*beta*proj-freq*mass*proj/energy)
        assert zero(proj*chi*proj-s*freq*proj/energy)
        if freq==1:
            projectors[mass,s] = asnum(proj)
        states.append([mass,freq,s,freq*energy,s*freq/energy,freq*mass/energy])
        if mass==0:
            assert zero(proj*(one-freq*s*chi))
            assert zero(proj.T*J*proj)
assert zero((one+alpha).T*J*(one+alpha))
assert Matrix.vstack(one-alpha,one-beta).rank()==4
assert Matrix.vstack(one-alpha,one+beta).rank()==4
assert np.allclose(projectors[0,1].conj(),projectors[0,-1])
save(out,'states','mass frequency helicity energy chirality scaled_copy_charge',states)

# Charge preservation by the proposed nonlinear lifts.
a = Matrix([1,2,3,4])
b = Matrix([2,-1,1,3])
qa = -(a.T*J*b)[0]
lifts = []
for degree in [2,4,6]:
    u,v = Y*a,Y*b
    def rate(x):
        return Matrix.ones(12,1) if degree==2 else x.applyfunc(lambda y:1+y**(degree-2))
    shared = Matrix.ones(12,1) if degree==2 else Matrix([
        1+(x*x+y*y)**((degree-2)//2) for x,y in zip(u,v)])
    for name,wa,wb in [('separate',rate(u),rate(v)),('shared',shared,shared)]:
        da = X.T*diag(*wa)*u
        db = X.T*diag(*wb)*v
        dq = -(da.T*J*b+a.T*J*db)[0]
        if name=='shared' or degree==2:
            assert dq==0
        else:
            assert dq!=0
        lifts.append([degree,name,qa,dq])
save(out,'lifts','degree model initial_charge derivative',lifts)
print('lifts',lifts)

# Recreate the 358 variational experiment, now resolving helicity and signed charge.
x,y,j,m = [asnum(t).real for t in (X,Y,J,M)]
mi = np.linalg.inv(m)
period = 2*np.pi/np.sqrt(18)
init = np.arange(1.,5.)/np.sqrt(126)
g = asnum(mat(next(r['action'] for r in read(357,'parity') if r['event_sign']=='-1'))).real
runs = []
for degree in [2,4,6]:
    def rhs(time,state):
        z,h = state[:4],state[4:].reshape(4,4)
        sz = y@z
        w = np.zeros(12) if degree==2 else sz**(degree-2)
        return np.r_[x.T@((1+w)*sz),(x.T@((1+(degree-1)*w)[:,None]*y)@h).ravel()]
    for leg,transform in [('seed',np.eye(4)),('mirror',g)]:
        for tol in (1e-9,1e-12):
            sol = solve_ivp(rhs,(0,10*period),np.r_[transform@init,np.eye(4).ravel()],
                            method='DOP853',rtol=tol,atol=tol/100,t_eval=[period,10*period])
            assert sol.success
            for window,state in zip([1,10],sol.y.T):
                h = state[4:].reshape(4,4)
                residual = np.max(abs(h.T@j@h-j))
                assert residual<1e-6
                for mass,s in product([0,1],[1,-1]):
                    proj = transform@projectors[mass,s]@np.linalg.inv(transform)
                    helicity = s if leg=='seed' else -s
                    rho = h@proj@mi@h.T
                    gain = np.trace(m@rho).real
                    signed = np.trace(1j*np.sqrt(18)*j@rho).real
                    assert abs(signed-mass/np.sqrt(1+mass**2))<1e-6
                    back = (np.eye(4)+(-asnum(alpha)+mass*asnum(beta))/np.sqrt(1+mass**2))@(
                        np.eye(4)-s*asnum(hel))/4
                    back = transform@back@np.linalg.inv(transform)
                    assert np.allclose(back,transform@(
                        asnum(beta)@projectors[mass,-s]@asnum(beta))@np.linalg.inv(transform))
                    reverse_gain = np.trace(m@h@back@mi@h.T).real
                    forward = transform@(projectors[mass,1]+projectors[mass,-1])@np.linalg.inv(transform)
                    outside = np.trace(m@(np.eye(4)-forward)@rho).real
                    runs.append([degree,leg,tol,window,mass,helicity,gain,signed,residual,
                                 reverse_gain,outside])
save(out,'transfer','degree leg tol periods mass helicity gain scaled_copy_charge symplectic_error reversed_direction_gain outside_initial_positive_subspace',runs)
def lookup(deg,leg,tol,window,mass,s):
    return next(row for row in runs if row[:6]==[deg,leg,tol,window,mass,s])


for deg,leg,tol,window,mass,s in product([2,4,6],['seed','mirror'],[1e-9,1e-12],[1,10],[0,1],[1,-1]):
    row = lookup(deg,leg,tol,window,mass,s)
    other = lookup(deg,leg,tol,window,mass,-s)
    assert abs(row[6]-other[6]+row[9]-other[9])<1e-8
    assert abs(row[6]-lookup(deg,'mirror' if leg=='seed' else 'seed',tol,window,mass,-s)[6])<1e-6
    if mass==0:
        assert abs(row[6]-lookup(deg,leg,tol,window,mass,-s)[6])<1e-10
    if tol==1e-12:
        assert abs(row[6]-lookup(deg,leg,1e-9,window,mass,s)[6])<1e-5
for prior in read(358,'runs'):
    row = lookup(int(prior['degree']),prior['leg'],float(prior['tol']),int(prior['periods']),0,1)
    assert abs(row[6]-float(prior['gain_plus']))<1e-6
for row in runs:
    if row[2]==1e-12 and row[3]==10 and row[4]:
        print(*row)
