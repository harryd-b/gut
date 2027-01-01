"""Phase 362. Integer lifts, modular rates and the nonlinear torque budget."""
from pathlib import Path
import csv
from itertools import combinations_with_replacement
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from phase161 import save
from phase235_core import A, L

out = Path(__file__).resolve().parents[1]/'data'/'phase362'
out.mkdir(exist_ok=True)


def read(n, name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'].astype(int)
    block = data['blocks']
    J = data['omega'].astype(int)
even = (x%2==0).all(axis=1)
X = x[block==0]
X = X[np.argsort(X%2@[8,4,2,1])]
assert np.array_equal((X@J@X.T)**2,A)
assert np.array_equal(np.unique(x[even]%2,axis=0),np.zeros((1,4)))
assert np.all((x[even]@J@X.T)%2==0)
assert np.array_equal((x[even]@J@X.T==0).all(axis=1),(x[even]==0).all(axis=1))


def moments(y,d):
    # Multiplicity of each monomial is the same in both catalogues.
    indices = list(combinations_with_replacement(range(4),d))
    return sp.Matrix([int(t) for t in y[:,indices].prod(axis=2).sum(axis=0)])


shells = []
groups = [x[even & (block==k)] for k in np.unique(block[even])]
coefficients = []
for d in (2,4,6,8):
    base = moments(X,d)
    values = [moments(y,d) for y in groups]
    print('degree',d,'rank including shortest',sp.Matrix.hstack(base,*values).rank())
    ratios = []
    for v in values:
        ratio = v[0]/base[0]
        ratios.append(str(ratio) if v==ratio*base else 'distinct')
    coefficients.append(ratios)
for i,(k,y) in enumerate(zip(np.unique(block[even]),groups)):
    copies = np.any(np.all(y[:,None,:]==2*X,axis=2) |
                    np.all(y[:,None,:]==-2*X,axis=2),axis=1)
    shells.append([k,len(y),int((y==0).all(axis=1).sum()),int(copies.sum()),
                   *[r[i] for r in coefficients]])
assert all(t[4]!='distinct' for t in shells)
print('shells',shells)
save(out,'lifts','block count exact_zero doubled moment2 moment4 moment6 moment8',shells)

# Thirteen vertices. Uniform springs are additional, absent at k=0.
actions = [list(map(int,r['sites'].split())) for r in read(341,'operations')]
assert all(np.array_equal(L[np.ix_(p,p)],L) for p in actions)
assert len({p[0] for p in actions})==12
lap = np.pad(L,((0,1),(0,1)))
edges = np.column_stack((np.eye(12),-np.ones(12)))
assert sp.Matrix(lap).rank()==11
spectra = []
for k in (0,.05,.5,1):
    freq2 = np.linalg.eigvalsh(np.eye(13)+lap+k*edges.T@edges)
    expected = sorted([1,1+13*k]+[1+k+i for i in [4]*3+[6]*2+[8]*6])
    np.testing.assert_allclose(freq2,expected,atol=1e-12)
    spectra.extend([k,i,t] for i,t in enumerate(freq2))
save(out,'springs','strength index squared_frequency',spectra)

# 338: gamma0,gamma1 are unitarily equivalent to Z,X with a spectator factor.
# Drop that multiplicity, which cancels in the normalized RMS rate.
def rates(angle, link, q0, weight):
    n = len(angle)
    c,s = np.cos(angle),np.sin(angle)
    q = np.r_[np.full(12,.5),q0]
    rho = np.eye(2*n)
    rho[::2,::2] += np.diag(q*c)
    rho[1::2,1::2] -= np.diag(q*c)
    rho[::2,1::2] = rho[1::2,::2] = np.diag(q*s)
    adj = np.pad(.06*A,((0,1),(0,1)),constant_values=link)
    adj[-1,-1] = 0
    rho += np.kron(adj,np.eye(2))
    scaling = np.repeat(np.r_[np.ones(12),np.sqrt(weight)],2)
    rho *= np.outer(scaling,scaling)
    p,v = np.linalg.eigh(rho/rho.trace())
    assert p.min()>0
    a,b = v[::2],v[1::2]
    tangent = (-s[:,None,None]*(a[:,:,None]*a[:,None,:]-b[:,:,None]*b[:,None,:])
               +c[:,None,None]*(a[:,:,None]*b[:,None,:]+b[:,:,None]*a[:,None,:]))
    gap = np.log(p[:,None]/p[None,:])
    weights = tangent**2*(p[:,None]+p[None,:])
    w = np.sqrt((weights*gap**2).sum((1,2))/weights.sum((1,2)))
    return w,p.min()


S = np.array([[1 if a=='+' else -1 for a in r['pattern']] for r in read(329,'signs')[1:]]).T
profile = np.genfromtxt(out.parent/'phase337'/'profile.csv',delimiter=',',names=True)
angles = np.column_stack([profile['primary']]+[
    np.arcsin(profile['X'+str(i)])*np.sign(S[:,i-1]@S[:,0]) for i in range(2,11)])@S.T
archived = read(358,'profile')
checks = []
for name,theta in [('archived',angles),('aligned',np.outer(angles@S[:,0]/12,S[:,0]))]:
    reference = np.array([[float(r['w'+str(i)]) for i in range(12)]
                          for r in archived if r['input']==name and float(r['hopping'])==.06])
    for link,q0,weight,phase in [(0,.5,1,0),(0,.2,4,1),(0,.8,.25,0),
                                 (.02,.5,1,0),(.02,.5,1,np.pi/2),(.04,.5,1,0)]:
        rows = []
        for i,vec in enumerate(theta):
            w,low = rates(np.r_[vec,phase],link,q0,weight)
            delta = w[:-1]-reference[i]
            relative = w[:-1]/w[:-1].mean()-reference[i]/reference[i].mean()
            rows.append([low,w[-1],abs(delta).max(),abs(relative).max()])
        low,clock,change,rel = np.array(rows).T
        if not link:
            assert max(change)<1e-12
            np.testing.assert_allclose(clock,np.log((1+q0)/(1-q0)),atol=1e-12)
        checks.append([name,link,q0,weight,phase,len(rows),min(low),min(clock),max(clock),
                       max(change),max(rel)])
        print(checks[-1])
save(out,'modular','profile link contrast weight phase samples min_probability clock_min clock_max max_change max_relative_change',checks)

# Exploratory: normalize each shell to the same mean squared amplitude as X.
z = sp.Matrix(sp.symbols('z:4'))
Y = sp.Matrix(X@J)
r = (Y*z).dot(Y*z)
flow = sp.Matrix(X.T)*Y*z
comparisons = []
for d in (6,8):
    basis = list(combinations_with_replacement(range(4),d))
    def poly(y):
        coeff = moments(y,d)
        return sp.Poly(sum(int(v)*sp.factorial(d)*sp.prod(z[i]**b/sp.factorial(b)
                       for i,b in enumerate([idx.count(j) for j in range(4)]))
                       for idx,v in zip(basis,coeff) if v),*z)

    base = poly(X@J).as_expr()/12
    for row,y in zip(shells,groups):
        if not int(row[4]):
            continue
        scale = sp.Rational(12*int(row[4]),len(y))
        combined = sp.expand(base+poly(y@J).as_expr()/(len(y)*scale**(d//2)))
        radial = sp.Poly(r**(d//2),*z)
        ratio = sp.Poly(combined,*z).LC()/radial.LC()
        residual = sp.expand(combined-ratio*radial.as_expr())
        derivative = sp.expand(sp.Matrix([combined]).jacobian(z).dot(flow))
        comparisons.append([row[0],d,str(scale),str(ratio) if residual==0 else 'distinct',
                            int(derivative==0)])
print('radial and clock matches', [v for v in comparisons if v[-1] or v[-2]!='distinct'])
assert [(v[0],v[1]) for v in comparisons if v[-1]]==[(i,6) for i in [37,52,60,83]]
for i in [37,52,60,83]:
    # Independent expansion of site powers, retaining path multiplicity.
    W = sp.Matrix(x[even & (block==i)]@J)
    sextic = sum(t**6 for t in Y*z)/12 + sum(t**6 for t in W*z)/(W.rows*8**3)
    assert sp.expand(sextic-5*r**3/864)==0
save(out,'pairs','block degree mean_square_ratio radial_coefficient clock_invariant',comparisons)

# Full quartic dynamics. E rotates both the H plane and its aligned partner.
h = [np.array([float(sp.Rational(t)) for t in r['site_vector'].split()])
     for r in read(352,'basis') if r['name'].startswith('H')]
B = np.column_stack([v/np.linalg.norm(v) for v in h[::-1]])
T = B@np.array([[0,-1],[1,0]])@B.T
D = np.diag(S[:,0])
E = T+D@T@D
E2 = E@E
K = np.eye(12)+L
assert np.allclose(E@K,K@E) and np.allclose(E2@E,-E)
assert np.allclose(E@np.ones(12),0)
# Test the natural pullback of a carrier-only correction to the whole graph.
vectors = [sp.Matrix([sp.Rational(t) for t in row['site_vector'].split()])
           for row in read(352,'basis') if row['name'].startswith('H')]
h1,h2 = vectors
rotation = (h1*h2.T-h2*h1.T)/(h1.norm()*h2.norm())
signs = sp.diag(*S[:,0].tolist())
extended = rotation+signs*rotation*signs
np.testing.assert_allclose(np.array(extended,float),E,atol=1e-14)
for left,right in combinations_with_replacement(Y.T.nullspace(),2):
    v = left+right
    v = v*sp.ilcm(*[t.q for t in v])
    torque = sp.simplify(-v.applyfunc(lambda t:t**3).dot(extended*v))
    if torque!=0:
        assert Y.T*v==sp.zeros(4,1)
        print('invisible witness',list(v),torque)
        break
else:
    raise AssertionError('missing torque witness')


def run(model,initial_momentum,tol):
    def evaluate(state):
        x,p = state[:12],state[12:24]
        angle,momentum = state[-2:]
        moving = model=='rotor'
        spring = .05 if model=='star' else 0
        N = 1+.2*np.cos(angle) if model=='lapse' else 1
        R = np.eye(12)-np.sin(angle)*E+(1-np.cos(angle))*E2 if moving else np.eye(12)
        y = R@x
        H = (p@p+x@K@x)/2 + np.sum(y**4)/4
        energy = N*H+momentum**2/2+spring*np.sum((x-angle)**2)/2
        force = -N*(K@x+R.T@(y**3))-spring*(x-angle)
        reaction = spring*np.sum(x-angle)
        if moving:
            reaction += (y**3)@(E@y)
        if model=='lapse':
            reaction += .2*np.sin(angle)*H
        return np.r_[N*p,force,momentum,reaction],energy,p@E@x

    grid = np.linspace(0,20*np.pi/np.sqrt(7),2001)
    init = np.r_[B[:,0],np.sqrt(7)*B[:,1],0.,initial_momentum]
    sol = solve_ivp(lambda t,state:evaluate(state)[0],(0,grid[-1]),init,
                    method='DOP853',t_eval=grid,rtol=tol,atol=tol/100)
    assert sol.success
    energy,q = np.array([evaluate(v)[1:] for v in sol.y.T]).T
    momentum = sol.y[-1]
    drift = max(abs(q-q[0]))
    total = max(abs(q-q[0]+momentum-initial_momentum))
    assert np.ptp(energy)<1e-6 and drift>1e-7
    if model=='rotor':
        assert total<1e-6
    else:
        assert total>1e-6
    return [model,initial_momentum,tol,np.ptp(energy),drift,total,min(momentum),max(momentum)]


orbits = []
for model,momentum in [('isolated',0),('lapse',1),('star',0),('rotor',0),('rotor',1),('rotor',4)]:
    for tol in (1e-9,1e-12):
        orbits.append(run(model,momentum,tol))
    print(orbits[-1])
    assert np.allclose(orbits[-2][4:],orbits[-1][4:],atol=2e-7,rtol=1e-7)
save(out,'orbits','model initial_momentum tolerance energy_range circulation_drift sum_drift min_momentum max_momentum',orbits)
