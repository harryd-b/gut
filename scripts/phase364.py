"""Phase 364. Event moments, canonical coordinates and full torque tests."""
import csv
from pathlib import Path
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from phase161 import save
from phase235_core import L

out = Path(__file__).resolve().parents[1]/'data'/'phase364'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def mat(t):
    return s.Matrix(4,4,[s.sympify(v) for v in t.split()])


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    X = s.Matrix(data['readings'][data['blocks']==0].astype(int).tolist())
    J = s.Matrix(data['omega'].astype(int).tolist())
C = X.T*X*J/s.sqrt(18)
A,B = [mat(r['matrix4']) for r in read(354,'vector')][-2:]
assert A*B==C and C**2==-s.eye(4)
assert C*A-A*C==2*B and C*B-B*C==-2*A
seed = s.Matrix([1 if t=='+' else -1 for t in read(329,'signs')[1]['pattern']])
h1,h2 = [s.Matrix([s.Rational(v) for v in r['site_vector'].split()])
         for r in read(352,'basis') if r['name'].startswith('H')]
U = s.Matrix.hstack(h2/h2.norm(),h1/h1.norm())
V = s.diag(*seed)*U
j = s.Matrix([[0,-1],[1,0]])
T,R = U*j*U.T,V*j*V.T
E,F = T+R,(T-R)/2
lap = s.Matrix(L.tolist())
assert lap*U==6*U and lap*V==8*V and U.T*V==s.zeros(2)
ops = []
for i,r in enumerate(read(357,'parity')):
    g = mat(r['action'])
    sign = int(r['event_sign'])
    p = list(map(int,r['permutation'].split()))
    assert g.T*J*g==J and g*C==C*g
    assert g*A==sign*A*g and g*B==sign*B*g
    aligned = seed.extract(p,[0])==seed
    if aligned:
        m = U.T*U.extract(p,[0,1])
        assert m.det().simplify()==sign and m.T*m==s.eye(2)
        assert V*m==V.extract(p,[0,1]) and U*m==U.extract(p,[0,1])
        assert E.extract(p,p)==sign*E and F.extract(p,p)==sign*F
    ops.append([i,sign,int(aligned),1,sign,sign])
assert len(ops)==48 and sum(r[2] for r in ops)==12
save(out,'actions','index event aligned clock A B',ops)
print('reversals',sum(r[1]<0 for r in ops),sum(r[2] and r[1]<0 for r in ops))

# Quadratic observable with Hessian M has value tr(M Sigma)/2 on a
# centered state. Brackets of these moments close exactly.
omega = s.diag(J,J)
zero = s.zeros(4)
def cross(g):
    return zero.row_join(-J*g/4).col_join((J*g/4).row_join(zero))


def bracket(a,b):
    return (a*omega*b-b*omega*a).applyfunc(s.simplify)


H = s.diag(-J*C/2,-J*C/2)
X1,Y1 = 2*cross(A),-2*cross(B)
assert bracket(X1,Y1)==H and bracket(X1,H)==Y1 and bracket(Y1,H)==-X1
assert all(m==m.T for m in (X1,Y1,H))
# Darboux coordinates on positive sheets.
a,b = s.symbols('a b', real=True)
h,k = s.symbols('h k',positive=True)
poisson = s.Matrix([[0,h,b],[-h,0,-a],[-b,a,0]])
assert poisson*s.Matrix([-a,-b,h])==s.zeros(3,1)
q,p = [v*s.sqrt(2/(h+k)) for v in [a,b]]
jac = s.Matrix([q,p,h]).jacobian([a,b,h])
test = (jac*poisson*jac.T).applyfunc(s.simplify)
def reduce_leaf(f):
    return s.simplify(s.together(f).subs(a*a,h*h-k*k-b*b))


assert reduce_leaf(test[0,1]-1)==0
assert s.simplify(test[0,2]-p)==0 and s.simplify(test[1,2]+q)==0
assert reduce_leaf(h-k-(q*q+p*p)/2)==0
states = []
base = -C*J
for r in read(355,'states')[:5]:
    Z = mat(r['event'])
    W = Z*J
    cov = base.row_join(W).col_join(W.T.row_join(base))
    vals = [s.simplify((m*cov).trace()/2) for m in [X1,Y1,H]]
    x,y,energy = vals
    assert x==s.simplify(-(Z*A).trace()/2) and y==s.simplify((Z*B).trace()/2)
    cas = s.sqrt(energy**2-x*x-y*y)
    scale = s.sqrt(2/(energy+cas))
    assert cas==2*s.sympify(r['min_symplectic'])
    states.append([r['case'],*map(str,vals),str(cas),float(scale*x),float(scale*y)])
save(out,'states','case X Y h k q p',states)
print(states)

# Relative harmonic angle and momentum. A local chart where both radii are nonzero.
x1,x2,y1,y2 = s.symbols('x1 x2 y1 y2',real=True)
x = U*s.Matrix([x1,x2])+V*s.Matrix([y1,y2])
grad = T*x/(x1**2+x2**2)-R*x/(y1**2+y2**2)
assert s.simplify(grad.dot(F*x))==1 and s.simplify(grad.dot(E*x))==0
assert E*F==F*E and lap*F==F*lap
# Aligned angles, so the rotating potential equals the local one.
common = s.ones(12,1)
relative = []
for u,v in [(1,1),(1,2),(2,1)]:
    z = common+(u*s.eye(12)+v*s.diag(*seed))*(2*h2+h1)
    cube = z.applyfunc(lambda t:t**3)
    residual = [s.simplify(cube.dot(m*z)) for m in (E+F,F,s.zeros(12))]
    relative.append([u,v,*map(str,residual)])
print(relative)
assert any(row[3]!='0' for row in relative)
save(out,'relative','H_scale partner_scale bare_derivative E_dressed_derivative full_dressed_derivative',relative)
# Check the angular chart. F gives opposite half turns when theta advances 2 pi.
def quartic(z):
    return s.expand(sum(t**4 for t in z)/4)


cuts = []
for name,w in [('H',2*h2),('partner',s.diag(*seed)*2*h2),
               ('both',2*h2+s.diag(*seed)*2*h2)]:
    # A partner-only displacement needs a seed-shaped offset to break its sign symmetry.
    offset = seed if name=='partner' else common
    plus,minus = quartic(offset+w),quartic(offset-w)
    assert plus!=minus and E*offset==s.zeros(12,1)
    cuts.append([name,plus,minus])
print('branch tests',cuts)
save(out,'cuts','active offset_plus offset_minus',cuts)

# Exploratory smooth control. Complex multiplication by conjugate(w),
# w = H * conjugate(partner) / scale, in real coordinates.
def smooth(z,scale):
    a,b = U.T*z,V.T*z
    mult = (a.dot(b)*s.eye(2)-a.dot(j*b)*j)/scale
    return (z-U*a-V*b+U*mult**2*a+V*mult*b).applyfunc(s.expand)


step = s.Symbol('step',real=True)
def variation(z,g,scale):
    y = smooth(z+step*g*z,scale)
    return s.simplify(y.subs(step,0).applyfunc(lambda t:t**3).dot(y.diff(step).subs(step,0)))


ref = 2*h2+h1
scale = ref.dot(ref)
checks = []
for name,z in [('aligned',common+ref+s.diag(*seed)*ref),
               ('half',common+(ref+s.diag(*seed)*ref)/2),
               ('H_only',common+ref),('partner_only',seed+s.diag(*seed)*ref),
               ('invisible',s.Matrix([-2,1,1,1,0,0,-1,0,0,0,1,0]))]:
    y = smooth(z,scale)
    dQ,dP = -variation(z,E,scale),-variation(z,T,scale)
    assert s.simplify(dQ+dP)==0
    if name=='aligned':
        assert y==z and dQ!=0
    checks.append([name,quartic(z),quartic(y),dQ,dP])
print('smooth control',checks)
save(out,'smooth','case original modified Qdot Pdot',checks)

# Phase 363 witnesses at zero event coordinate. Compare site-only and
# joint derivatives, including the clock restoring force away from zero.
witnesses = []
for name,z in [('invisible',s.Matrix([-2,1,1,1,0,0,-1,0,0,0,1,0])),
               ('square',common+h1+2*h2),('common',common)]:
    torque = s.simplify(-z.applyfunc(lambda t:t**3).dot(E*z))
    witnesses.append([name,str(torque),str(-torque),0])
assert witnesses[0][1]=='-sqrt(3)' and s.sympify(witnesses[1][1])==64*s.sqrt(3)
save(out,'witnesses','state bare_Qdot moving_pdot_at_zero moving_total_at_zero',witnesses)

# Paired event sheet times the independent 361 field, as a diagnostic only.
e = np.array(E,float)
e2 = e@e
K = np.eye(12)+L
basis = np.array(U,float)
def orbit(kind,rate,start,tol):
    def dynamics(state):
        x,p = state[:12],state[12:24]
        q0,p0 = state[24:26]
        theta = 0 if kind=='bare' else q0
        rot = np.eye(12)-np.sin(theta)*e+(1-np.cos(theta))*e2
        y = rot@x
        restoring = 0 if kind=='free' else rate
        energy = ((p@p+x@K@x+rate*p0**2+restoring*q0**2)/2 + np.sum(y**4)/4)
        force = -K@x-rot.T@(y**3)
        response = 0 if kind=='bare' else (y**3)@(e@y)
        return (np.r_[p,force,rate*p0,response-restoring*q0,q0],
                energy,p@e@x)
    startfield = np.r_[basis[:,0],np.sqrt(7)*basis[:,1]]
    init = np.r_[startfield,start,0.]
    grid = np.linspace(0,20*np.pi/np.sqrt(7),2001)
    sol = solve_ivp(lambda t,z:dynamics(z)[0],(0,grid[-1]),init,t_eval=grid,
                    method='DOP853',rtol=tol,atol=tol/100)
    assert sol.success
    energy,charge = np.array([dynamics(z)[1:] for z in sol.y.T]).T
    momentum = sol.y[-2]
    sum_change = charge-charge[0]+momentum-momentum[0]
    corrected = sum_change+(0 if kind=='free' else rate)*sol.y[-1]
    result = [kind,rate,*start,tol,np.ptp(energy),np.max(abs(charge-charge[0])),
              np.max(abs(sum_change)),np.max(abs(corrected)),min(momentum),max(momentum)]
    assert result[5]<1e-6
    if tol==1e-12:
        assert result[5]<1e-9 and ((result[7]<1e-9)==(kind=='free'))
    if kind!='bare':
        assert result[8]<1e-6
    return result


orbits = []
for kind in ['bare','dressed','free']:
    for rate in [1.,2*np.log(3)]:
        for index in (0,2,3):
            start = states[index][-2:]
            pair = [orbit(kind,rate,start,tol) for tol in (1e-9,1e-12)]
            assert np.allclose(pair[0][6:],pair[1][6:],atol=2e-7,rtol=1e-7)
            orbits.extend(pair)
            if rate==1:
                print(pair[-1])
save(out,'orbits','model rate q0 p0 tolerance energy_range Q_drift total_drift integral_error min_p max_p',orbits)
