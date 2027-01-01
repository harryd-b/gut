"""Phase 361. Exact mode and closure tests, plus conditional phase transport."""
import csv
from pathlib import Path
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from phase235_core import L
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase361'
out.mkdir(exist_ok=True)


def read(n, name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = s.Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = s.Matrix(data['omega'].astype(int).tolist())
Y = X*J
O = X*J*X.T
I = s.eye(12)
lap = s.Matrix(L.tolist())
assert O.multiply_elementwise(O)==6*I-lap
seeds = s.Matrix([[1 if a=='+' else -1 for a in r['pattern']]
                  for r in read(329,'signs')[1:]]).T
assert lap*seeds==8*seeds and seeds.rank()==6
bands = (0,4,6,8)
P = {}
rows = []
for k in bands:
    p = I
    for j in bands:
        if j!=k:
            p = p*(lap-j*I)/(k-j)
    assert p*p==p and lap*p==k*p
    P[k] = p
    dyads = s.Matrix.hstack(*[(X.T*s.diag(*v)*Y).reshape(16,1) for v in p.columnspace()])
    rows.append([k,p.rank(),(p*Y).rank(),(p*O*p).rank(),dyads.rank(),
                 (p*seeds).rank(),np.sqrt(1+k)])
assert sum(P.values(),s.zeros(12))==I
assert s.Matrix.vstack(*(p*Y for p in P.values())).rank()==4
save(out,'bands','eigen dimension linear_rank poisson_rank dyad_rank seed_rank frequency',rows)
print(rows)
# The quartets are equal-value groups of the plane.
h = [s.Matrix([s.Rational(a) for a in r['site_vector'].split()])
     for r in read(352,'basis') if r['name'].startswith('H')]
B = s.Matrix.hstack(*(v/v.norm() for v in h[::-1]))
assert B*B.T==P[6]
T = B*(-J[:2,:2])*B.T
assert T*T==-P[6] and T.T==-T
a,b,c = s.symbols('a b c',real=True)
z = B*s.Matrix([a,b])
def expr(f):
    return str(s.factor(f))


polys = []
for d in (2,4,6):
    V = s.expand(sum(t**d for t in z)/d)
    force = z.applyfunc(lambda t:t**(d-1))
    outside = (I-P[6])*force
    assert all(s.expand(t)==0 for t in (I-P[0])*outside)
    torque = s.expand(-(T*z).dot(force))
    mixed = s.expand(-(T*z).dot(z.applyfunc(lambda t:(t+c)**(d-1))))
    polys.append([d,expr(V),expr(torque),expr(outside[0]),expr(mixed)])
    assert (torque==0)==(d<6) and (mixed==0)==(d==2)
    if d==4:
        assert s.expand(V-(a*a+b*b)**2/32)==0
save(out,'local','degree energy torque outside_per_site torque_with_common',polys)
print(polys)
# Full 323 real tangent branch. A positive site multiplier acts on normal amplitudes.
ps = {k:np.array(p,float) for k,p in P.items()}
basis = np.array(B,float)
rot = np.array(T,float)
root = sum((1+k)**.25*p for k,p in ps.items())
# Follow-up after observing leakage without splitting on the aligned profiles.
extensions = []
for i in range(seeds.cols):
    D = s.diag(*seeds[:,i])
    extension = T+D*T*D
    assert extension*D==D*extension
    compressed = B.T*D*lap*D*B
    j2 = B.T*T*B
    obstruction = (compressed*j2-j2*compressed).rank()
    extensions.append([i+1,((I-P[8])*D*B).rank(),(extension*lap-lap*extension).rank(),
                       (extension*B-T*B).rank(),obstruction])
print(extensions)
save(out,'extensions','seed outside_R_rank lap_comm_rank change_on_H_rank obstruction_rank',extensions)
D = s.diag(*seeds[:,0])
E = T+D*T*D
assert E*lap==lap*E and E*B==T*B and E.rank()==4
assert D*B==P[8]*D*B
ext = np.array(E,float)
print('original Poisson symmetry defect rank', (E*O-O*E).rank())
u,v = s.symbols('u v',real=True)
f = z+D*B*s.Matrix([u,v])
cube = f.applyfunc(lambda y:y**3)
assert s.expand((E*f).dot(cube))==0
assert all(s.expand(t)==0 for t in (I+E*E-P[0]-D*P[0]*D)*cube)
# The rotation cannot be shared across all ten signed rate contrasts.
assert len({tuple(seeds[i,:]) for i in range(12)})==12
initial = basis@np.array([1,1j])/np.sqrt(2)
results = []
for r in read(358,'profile'):
    w = np.array([float(r['w'+str(i)]) for i in range(12)])
    assert min(w)>0
    G = root@np.diag(w/w.mean())@root
    vals,U = np.linalg.eigh(G)
    assert np.all(vals>0)
    pair = vals[4:6]
    time = 2*np.pi/np.sqrt(7)
    final = U@(np.exp(-1j*vals*time)*(U.T@initial))
    powers = [np.linalg.norm(ps[k]@final)**2 for k in bands]
    assert abs(sum(powers)-1)<1e-12
    q = np.vdot(final,1j*rot@final).real
    results.append([r['input'],r['hopping'],r['radius'],np.ptp(w)/w.mean(),
                    np.linalg.norm(G@rot-rot@G),np.linalg.norm((np.eye(12)-ps[6])@G@basis),
                    np.ptp(pair)*time,*powers,1-q,np.linalg.norm(G@ext-ext@G),
                    abs(1-np.vdot(final,1j*ext@final).real)])
    if r['input']=='aligned':
        assert max(results[-1][-2:])<1e-12
assert len(results)==1806
save(out,'rates','input hopping radius contrast commutator mixing phase_split C W H R charge_loss extended_comm extended_error',results)
for label in ('archived','aligned'):
    for hop in (0,.025,.06):
        subset = np.array([v[3:] for v in results if v[0]==label and float(v[1])==hop])
        print(label,hop,subset.max(axis=0))
        if not hop:
            assert subset.max(axis=0)[[1,2,3,4,5,7,8]].max()<1e-12

# Direct nonlinear oscillator test. No projection in full runs.
records = []
for d in (2,4,6):
    for projected in (False,True):
        proj = ps[6] if projected else np.eye(12)
        def rhs(t,state):
            x,p = np.split(state,2)
            force = (np.eye(12)+L)@x
            if d>2:
                force += proj@(x**(d-1))
            return np.r_[p,-force]

        initial_state = np.r_[basis[:,0],np.sqrt(7)*basis[:,1]]
        grid = np.linspace(0,20*np.pi/np.sqrt(7),2001)
        for tol in (1e-9,1e-12):
            sol = solve_ivp(rhs,(0,grid[-1]),initial_state,method='DOP853',
                            t_eval=grid,rtol=tol,atol=tol/100)
            assert sol.success
            x,p = np.split(sol.y,2)
            E = (p*p+x*((np.eye(12)+L)@x)).sum(axis=0)/2
            if d>2:
                E += (x**d).sum(axis=0)/d
            Q = (p*(rot@x)).sum(axis=0)
            leak = np.linalg.norm((np.eye(12)-ps[6])@x,axis=0).max()
            drift = max(abs(Q-Q[0]))
            assert np.ptp(E)<1e-6
            records.append([d,int(projected),tol,E[0],np.ptp(E),leak,drift])
        assert np.allclose(records[-1][-2:],records[-2][-2:],atol=1e-7)
        if projected or d==2:
            assert leak<1e-10
        if d==2 or (d==4 and projected):
            assert drift<1e-9
        else:
            assert drift>1e-7
        print(records[-1])
save(out,'orbits','degree projected tolerance energy energy_range leakage charge_drift',records)
