"""Phase 365. Resonance certificates for the unmodified twelve-site quartic."""
import csv
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from phase161 import save
from phase235_core import L

out = Path(__file__).resolve().parents[1]/'data'/'phase365'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


lap = s.Matrix(L.tolist())
I = s.eye(12)
bands = (0,4,6,8)
h1,h2 = [s.Matrix([s.Rational(a) for a in r['site_vector'].split()])
         for r in read(352,'basis') if r['name'].startswith('H')]
seed = s.Matrix([1 if t=='+' else -1 for t in read(329,'signs')[1]['pattern']])
D = s.diag(*seed)
T = (h1*h2.T-h2*h1.T)/(h1.norm()*h2.norm())
R = D*T*D
E = T+R
assert lap*T==6*T and lap*R==8*R and E.T==-E
v = s.Matrix([3,3,-1,3,1,-3,1,-1,-3,1,-3,-1])
assert lap*v==8*v
ones = s.ones(12,1)
a = 2*h2+h1
assert lap*a==6*a


def torque(x,g):
    return s.simplify(-x.applyfunc(lambda y:y**3).dot(g*x))


assert torque(v,E)==-16*s.sqrt(3)
assert torque(a,T)==0
# Average over independent starting phases in each frequency block.
# Coefficients multiply 8/3 times the average potential derivative.
basis = {}
skew,sym = [],[]
for l in bands:
    cols = (lap-l*I).nullspace()
    cols = [b*s.ilcm(*[t.q for t in b]) for b in cols]
    basis[l] = np.array(s.Matrix.hstack(*cols).tolist(),dtype=np.int64)
    for x,y in combinations(cols,2):
        skew.append((l,x*y.T-y*x.T))
    for x,y in combinations_with_replacement(cols,2):
        sym.append((l,x*y.T+y*x.T))
assert (len(skew),len(sym))==(19,31)


def arrays(items):
    return {l:np.array([np.array(m.tolist(),dtype=np.int64) if k==l else
                        np.zeros((12,12),dtype=np.int64) for k,m in items]) for l in bands}


A,B = arrays(skew),arrays(sym)
# Independent bound for all integer products in the vectorized constraints.
entry = 2*max(abs(v).sum(axis=1).max() for v in basis.values())
largest = max(abs(v).max() for v in [*A.values(),*B.values()])
assert 4*12*12*2*int(largest)*int(entry)**2*16*int(entry)**2 < 2**63
rng = np.random.default_rng(365)
rows,even,odd,history = [],[],[],[]
for active in [(0,),(4,),(6,),(8,),(4,6),(4,8),(6,8),bands]:
    for sample in range(40):
        U = {l:basis[l]@rng.integers(-2,3,(basis[l].shape[1],2)) for l in active}
        sq = {l:(u*u).sum(axis=1) for l,u in U.items()}
        total = 2*sum(sq.values())
        ar,br = np.zeros(19,dtype=np.int64),np.zeros(31,dtype=np.int64)
        for l,(u,w) in ((l,U[l].T) for l in active):
            weight = total-sq[l]
            ar += ((A[l]@u)*u+(A[l]@w)*w)@weight
            br += ((B[l]@w)*u-(B[l]@u)*w)@weight
        odd.append(ar.tolist())
        even.append(br.tolist())
        rows.append([' '.join(map(str,active)),sample,' '.join(map(str,ar)),' '.join(map(str,br))])
    history.append([' '.join(map(str,active)),len(odd),s.Matrix(odd).to_DM().rank(),
                    s.Matrix(even).to_DM().rank()])
print('ranks',history)
assert history[-1][-2:]==[19,27]
save(out,'ranks','added_bands cumulative_rows skew_rank symmetric_rank',history)
save(out,'constraints','bands sample skew symmetric',rows)

# Mixed standing wave. Extract x^2 y^2 from the torque, average cos^2 cos^2.
b,c = s.symbols('b c')
cert = []
for name,z in [('standing_R',v),('mixed',b*a+c*v)]:
    for label,g in [('T',T),('R',R),('E',E),('2T+R',2*T+R)]:
        poly = s.expand(torque(z,g))
        val = 3*poly/8 if name=='standing_R' else poly.coeff(b,2).coeff(c,2)/4
        cert.append([name,label,str(val)])
print(cert)
save(out,'torques','test generator average_coefficient',cert)
assert cert[4][2]=='16*sqrt(3)'

# Aligned two-rate clocks from 361. The physical displacement obeys
# ddot x = -(W K)^2 x where W=I+contrast*D and K=I+L.
w = s.Matrix([-2,1,1,-1,3,0,2,-3,-3,-1,3,0])
assert lap*w==4*w and lap*D*w==8*D*w+2*w
assert E*w==E*D*w==s.zeros(12,1)
warp = []
for sign in [1,-1]:
    cut = (I+sign*D)/2
    cross = s.simplify(sum(f*g*j**2 for f,g,j in zip(cut*a,T*a,w)))
    warp.append([sign,(cut*a).dot(a),(cut*w).dot(w),cross])
print('warp',warp)
assert [y[-1] for y in warp]==[-8*s.sqrt(3),24*s.sqrt(3)]
save(out,'warp','sign H_norm_squared W_norm_squared overlap',warp)
for m,expected in [(a,[[8,-1],[-1,8]]),(w,[[8,-3],[-1,6]])]:
    plane = s.Matrix.hstack((I+D)*m/2,(I-D)*m/2)
    G = (plane.T*plane).inv()*plane.T*(I+lap)*plane
    assert (I+lap)*plane==plane*G and G[0,1]*G[1,0]!=0
    assert G==s.Matrix(expected)
    print('K plane',G)

# Equal-frequency event clock: cross generators mix the common site with
# the compact oscillator. Test both quadratures at independent initial phases.
cross_clock = []
for label,cosine,sine in [('cos',1,0),('sin',0,1)]:
    # Common displacement cos t at every site. A second mode with coordinate
    # cosine*cos t + sine*sin t and normalized frequency one.
    cross_clock.append([label,12*s.Rational(3,8)*cosine,12*s.Rational(3,8)*sine])
assert s.Matrix([r[1:] for r in cross_clock]).det()!=0
save(out,'clock','phase coordinate_mix momentum_mix',cross_clock)

# Cross-check an exact maximal minor with unbounded Python integers.
def minor(items,mat,tag):
    dm = s.Matrix(mat)
    col = list(dm.to_DM().rref()[1])
    idx = list(dm[:,col].T.to_DM().rref()[1])
    det = dm.extract(idx,col).det(method='domain-ge')
    assert det!=0
    names = [str(l) for l,m in items]
    return [tag,' '.join(names),' '.join(map(str,idx)),' '.join(map(str,col)),str(det)]


save(out,'minors','kind column_bands rows columns determinant',
     [minor(skew,odd,'skew'),minor(sym,even,'symmetric')])

# Degree-six check in the invariant C + H plane. Construct a periodic
# trajectory satisfying the equations through third order, including C.
eps,t = s.symbols('eps t', real=True)
z = 4*h2+h1
cube = z.applyfunc(lambda y:y**3)
mu = cube.dot(ones)/12
beta = cube.dot(z)/z.dot(z)
assert cube==mu*ones+beta*z and mu!=0
cos3 = 4*t**3-3*t
displacement = eps*t*z + eps**3*(beta*cos3*z/224+
                                 mu*(t/8+cos3/248)*ones)
omega2 = 7+eps**2*3*beta/4
def second(f):
    return (1-t**2)*s.diff(f,t,2)-t*s.diff(f,t)


residual = (omega2*displacement.applyfunc(second)+(I+lap)*displacement+
            displacement.applyfunc(lambda f:f**3)).applyfunc(s.expand)
assert all(v.coeff(eps,i)==0 for v in residual for i in range(5))
six = s.expand(-displacement.applyfunc(lambda f:f**3).dot(T*displacement))
assert six.coeff(eps,4)==0
six = six.coeff(eps,6)
mean = sum(six.coeff(t,i)*s.binomial(i,i//2)/2**i for i in range(0,7,2))
print('sixth',mu,beta,six,mean)
assert mean!=0
assert mean==4935*s.sqrt(3)/31
save(out,'sixth','common cubic_frequency_factor torque_polynomial mean',[[mu,beta,six,mean]])

# Nonresonant correction on the pure R launch. Sample the free phase
# analytically by exact-degree trigonometric quadrature on each state.
K = np.eye(12)+L
e = np.array(E,float)
pr = np.array(lap*(lap-4*I)*(lap-6*I)/64,float)
angles = np.arange(16)*np.pi/8
weights = (np.sin(2*angles)+.5*np.sin(4*angles))/3
launch = np.array(v,float).ravel()
assert np.allclose(pr@launch,launch)


def cycle(amp,steps,tol):
    def dynamics(time,state):
        x,y = np.split(state,2)
        return np.r_[y,-K@x-x**3]
    grid = np.linspace(0,2*np.pi/3,steps)
    result = solve_ivp(dynamics,(0,grid[-1]),np.r_[amp*launch,np.zeros(12)],
                       method='DOP853',rtol=tol,atol=amp*tol/100,t_eval=grid)
    assert result.success
    x,y = np.split(result.y,2)
    energy = ((x*(K@x)+y*y)/2+x**4/4).sum(axis=0)
    charge = (y*(e@x)).sum(axis=0)
    u,w = pr@x,pr@y/3
    correction = np.zeros_like(charge)
    for angle,weight in zip(angles,weights):
        point = np.cos(angle)*u+np.sin(angle)*w
        torque_at_angle = -(point**3*(e@point)).sum(axis=0)
        correction += weight*torque_at_angle/len(angles)
    predicted = -6*np.sqrt(3)*grid
    raw = charge/amp**4
    corrected = raw+(correction-correction[0])/amp**4
    assert np.ptp(energy)/energy[0]<1e-8
    stride = (steps-1)//500
    return [amp,steps,tol,np.ptp(energy)/energy[0],raw[-1],corrected[-1],
            max(abs(raw-predicted)[::stride]),max(abs(corrected-predicted)[::stride])]


cycles = []
for amp in (.1,.05,.025,.0125,.00625):
    pair = [cycle(amp,501,1e-10),cycle(amp,1001,1e-12)]
    print(pair[-1])
    cycles.extend(pair)
    assert np.allclose(pair[0][4:],pair[1][4:],atol=1e-6,rtol=1e-7)
save(out,'cycles','amplitude samples tolerance energy_range_relative raw_end corrected_end raw_error corrected_error',cycles)
assert abs(cycles[-1][4]+4*np.pi*np.sqrt(3))<.001
assert np.allclose(np.array(cycles[1::2])[:-1,-1]/np.array(cycles[1::2])[1:,-1],4,rtol=.02)
