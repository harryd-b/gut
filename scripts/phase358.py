"""Revised Phase 358. Archived modular readout and separate classical controls."""
from pathlib import Path
import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag
from sympy import Matrix, symbols, expand, sympify, sqrt, Rational
from phase161 import save
from phase235_core import A
from phase307 import gamma

out = Path(__file__).resolve().parents[1]/'data'/'phase358'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def pack(t):
    return ' '.join(map(str,t))


def asmat(t):
    return np.array([float(sympify(s)) for s in t.split()]).reshape(4,4)


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = x[np.argsort(x%2@[8,4,2,1])]
    J = data['omega'].astype(int)
O = X@J@X.T
assert np.array_equal(O**2,A)
Y = X@J
M = Y.T@Y
U = X.T@Y
parity = [(list(map(int,r['permutation'].split())),int(r['event_sign']),asmat(r['action']))
          for r in read(357,'parity')]
odd = [Matrix(12,12,[sympify(r[key]) for r in read(357,'odd')])
       for key in ['rotation_boost','rotation_shift']]
F = np.array([m.tolist() for m in odd],float)
assert np.allclose(F.sum(1),0)
for perm,sign,g in parity:
    assert np.allclose(F[:,perm,:][:,:,perm],sign*F)
    assert np.allclose(g.T@M@g,M)
S = np.array([[1 if a=='+' else -1 for a in r['pattern']] for r in read(329,'signs')[1:]]).T
seeds = []
for j,s in enumerate(S.T):
    c = np.sign(S.T@s)
    aligned_seed = np.array_equal(S@c,4*s)
    if j==0:
        assert aligned_seed
    same = [sign for perm,sign,_ in parity if np.array_equal(s[perm],s)]
    flipped = [sign for perm,sign,_ in parity if np.array_equal(s[perm],-s)]
    seeds.append([j+1,pack(s),len(same),same.count(-1),flipped.count(-1),int(aligned_seed)])
    assert same.count(-1)>0
save(out,'seeds','seed signs stabiliser odd_fixed odd_flipped fourfold',seeds)


def twists(w):
    # The constant direction is exactly annihilated. Centre to reduce roundoff.
    v = w-np.mean(w)
    return np.einsum('i,kij,j->k',v,F,v)


def modular(theta,q,t):
    # Phase 338 tangent operators before taking the signed harmonic sums.
    unit = np.cos(theta)[:,None,None]*gamma[0]+np.sin(theta)[:,None,None]*gamma[1]
    tangent = -np.sin(theta)[:,None,None]*gamma[0]+np.cos(theta)[:,None,None]*gamma[1]
    rho = (np.eye(48)+q*block_diag(*unit)+t*np.kron(A,np.eye(4)))/48
    p,v = np.linalg.eigh(rho)
    assert p.min()>0 and abs(p.sum()-1)<1e-12
    local = v.reshape(12,4,48)
    b = np.einsum('iam,iab,ibn->imn',local.conj(),tangent,local,optimize=True)
    k = -np.log(p)
    weight = abs(b)**2*(p[:,None]+p[None,:])/2
    total = weight.sum((1,2))
    assert np.max(abs(total-1/12))<1e-12
    rate = np.sqrt((weight*(k[:,None]-k[None,:])**2).sum((1,2))/total)
    if t==0:
        assert np.max(abs(rate-np.log((1+q)/(1-q))))<1e-11
    return rate


table = np.genfromtxt(out.parent/'phase337'/'profile.csv',delimiter=',',names=True)
sign = np.sign(S.T@S[:,0])
angles = np.column_stack([table['primary']]+[
    np.arcsin(table['X'+str(i)])*sign[i-1] for i in range(2,11)])
theta = angles@S.T
aligned = np.outer(theta@S[:,0]/12,S[:,0])
profiles = []
for label,vals in [('archived',theta),('aligned',aligned)]:
    for t in (0,.025,.06):
        for radius,vec in zip(table['radius'],vals):
            w = modular(vec,.5,t)
            pair = twists(w)
            profiles.append([label,t,radius,np.ptp(w),*pair,*w])
            if label=='aligned':
                assert max(abs(pair))<1e-11
save(out,'profile','input hopping radius spread LK LP '+' '.join('w'+str(i) for i in range(12)),profiles)
print('profile errors',np.max(abs(theta-aligned)),flush=True)
for label in ['archived','aligned']:
    for t in (0,.025,.06):
        print(label,t,np.max(abs(np.array([r[3:6] for r in profiles if r[:2]==[label,t]])),axis=0))

# Exact tests in the commuting amplitude control.
z = Matrix(symbols('z:4',real=True))
y = Matrix(Y.tolist())*z
r = y.dot(y)
assert expand(sum(v**4 for v in y)-r*r/6)==0
# Post-registration: count all invariant polynomials, not just separable ones.
characters = []
for _,_,g in parity:
    T = Matrix(g.astype(int).tolist())
    traces = [(T**k).trace() for k in range(9)]
    h = [1]
    for d in range(1,9):
        h.append(sum(traces[k]*h[d-k] for k in range(1,d+1))/d)
    characters.append(h)
dims = [sum(col)/48 for col in zip(*characters)]
assert dims==[1,0,1,0,1,0,5,0,10]
save(out,'invariants','degree dimension',list(enumerate(dims)))
# Average the sextic energy contribution along the unperturbed compact orbit.
yc = Matrix(Y.tolist())*Matrix(U.tolist())*z/sqrt(18)
assert expand(Rational(5,16)*sum((a*a+b*b)**3 for a,b in zip(y,yc))-Rational(5,144)*r**3)==0
sq = y.applyfunc(lambda v:v**2)
assert all(expand((sq.T*m*sq)[0])==0 for m in odd)
assert all(m*Matrix.ones(12,1)==Matrix.zeros(12,1) for m in odd)
seed = Matrix([1,2,3,4])
raw = Matrix(Y.tolist())*seed
assert raw.dot(raw)==126
exact = []
for power in [2,4,6]:
    w = Matrix.zeros(12,1) if power==2 else raw.applyfunc(
        lambda v:Rational(v**(power-2),126**((power-2)//2)))
    pair = [(w.T*m*w)[0] for m in odd]
    if power==6:
        assert pair==[Rational(5040,126**4),228480*sqrt(2)/126**4]
    exact.append([power,*pair,*[(power-1)**2*a for a in pair]])
save(out,'initial','power drift_LK drift_LP tangent_LK tangent_LP',exact)
print('exact',exact,flush=True)
# Fixed planes give exact periodic controls for any of the three Hamiltonians.
planes = []
for idx,(_,sg,h) in enumerate(parity):
    fixed = (Matrix(h.astype(int).tolist())-Matrix.eye(4)).nullspace()
    if len(fixed)==2:
        W = Matrix.hstack(*fixed)
        assert sg==-1 and (W.T*Matrix(J.tolist())*W).det()>0
        planes.append([idx,sg,pack(W)])
assert len(planes)==12
save(out,'planes','action_index sign basis_row_major',planes)

# Future null controls at a marked origin. h is the tangent transfer, not a vertex.
D = [asmat(r['carrier4_row_major']) for r in read(354,'generators')]
B = asmat(read(354,'vector')[-1]['matrix4'])
C = 2*D[3]
P = [(np.eye(4)+s*1j*B)/2 for s in [-1,1]]
reflection = next((g,R) for (perm,sg,g),row in zip(parity,read(357,'parity')) if sg<0
                  for R in [np.array(list(map(int,row['tangent_matrix'].split()))).reshape(3,3)])
g,R = reflection
n = np.array([2.,-3.,6.])/7
init = np.arange(1.,5.)/np.sqrt(126)
period = 2*np.pi/np.sqrt(18)


def null(direction):
    gn = -2*sum(v*d for v,d in zip(direction,D[7:]))
    return [(np.eye(4)+C@gn)@p/2 for p in P]


def gain(h,proj):
    return np.trace(np.linalg.solve(M,proj.conj().T@h.conj().T@M@h@proj)).real


def field(z,degree):
    y = Y@z
    w = np.zeros(12) if degree==2 else y**(degree-2)
    drift = X.T@((1+w)[:,None]*Y)
    tangent = X.T@((1+(degree-1)*w)[:,None]*Y)
    return drift,tangent,twists(w)


def evolve(degree,start,rtol):
    def rhs(s,state):
        v,h = state[:4],state[4:20].reshape(4,4)
        d,a,pair = field(v,degree)
        return np.r_[d@v,(a@h).ravel(),pair]
    times = np.linspace(0,10*period,2001)
    result = solve_ivp(rhs,(0,times[-1]),np.r_[start,np.eye(4).ravel(),0.,0.],
                       t_eval=times,method='DOP853',rtol=rtol,atol=rtol/100)
    assert result.success
    return times,result.y.T


runs,series,summary = [],[],[]
for degree in [2,4,6]:
    for leg,start,direction in [('seed',init,n),('mirror',g@init,R@n)]:
        for tol in (1e-9,1e-12):
            times,states = evolve(degree,start,tol)
            zz = states[:,:4]
            values = zz@Y.T
            energy = (values**2).sum(1)/2
            if degree!=2:
                energy += (values**degree).sum(1)/degree
            err = max(abs(energy-energy[0]))
            assert err<1e-7
            pp = null(direction)
            assert all(abs(gain(np.eye(4),p)-1)<1e-12 for p in pp)
            for k in (200,2000):
                h = states[k,4:20].reshape(4,4)
                residual = np.max(abs(h.T@J@h-J))
                gains = [gain(h,p) for p in pp]
                response = [gain(h-np.eye(4),p) for p in pp]
                assert abs(gains[0]-gains[1])<1e-12 and abs(response[0]-response[1])<1e-12
                avg = states[k,-2:]/times[k]
                if degree!=6:
                    assert max(abs(avg))<1e-12
                runs.append([degree,leg,tol,k//200,err,residual,np.linalg.norm(zz[k]-start),
                             *avg,*gains,*response])
            if tol==1e-12:
                for k,s in enumerate(times):
                    drift,tan,pair = field(zz[k],degree)
                    series.append([degree,leg,s/period,*pair,*zz[k]])
                if leg=='seed':
                    ref = states
                    drift_values = np.array([field(s,degree)[-1] for s in zz])
                    for j in range(2):
                        col = drift_values[:,j]
                        summary.append([degree,j,col.min(),col.max(),np.mean(col**2)**.5])
                        if degree==6:
                            assert col.min() < -1e-6 and col.max()>1e-6
                else:
                    assert np.max(abs(zz-ref[:,:4]@g.T))<1e-8
                    assert np.max(abs(states[:,-2:]+ref[:,-2:]))<1e-8
                    for k in [200,2000]:
                        assert np.max(abs(states[k,4:20].reshape(4,4)@g-g@ref[k,4:20].reshape(4,4)))<1e-7
save(out,'runs','degree leg tol periods max_energy_error symplectic_error return_error mean_LK mean_LP gain_plus gain_minus change_plus change_minus',runs)
save(out,'history','degree leg periods LK LP z0 z1 z2 z3',series)
save(out,'ranges','degree component minimum maximum sampled_rms',summary)
for row in runs:
    if row[2]==1e-12 and row[1]=='seed':
        print(*row)
# A deliberately supplied chiral control, independent of the feedback.
plus,minus = null(n)
assert abs(gain(P[0],plus)-1)<1e-12 and abs(gain(P[0],minus))<1e-12
assert abs(gain(P[1],minus)-1)<1e-12 and abs(gain(P[1],plus))<1e-12
