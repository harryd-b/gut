"""Revised Phase 360. Exact classical identities and padded four-mode oscillator tests."""
import csv
from pathlib import Path
from itertools import product
from math import comb
import numpy as np
from scipy import sparse as sp
from sympy import Matrix, eye, sqrt, symbols, expand
from phase161 import save
from phase206 import decode, profile

out = Path(__file__).resolve().parents[1]/'data'/'phase360'
out.mkdir(exist_ok=True)


def read(n,name):
    with (out.parent/f'phase{n}'/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))


with np.load(out.parent/'phase125'/'Amax.npz') as data:
    x = data['readings'][data['blocks']==0].astype(int)
    X = Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = Matrix(data['omega'].astype(int).tolist())
Y = X*J
M = Y.T*Y
omega = sqrt(18)
metric = M/omega
assert metric*J*metric==J and metric.is_positive_definite
B = Matrix(4,4,list(map(int,read(354,'vector')[-1]['matrix4'].split())))
assert B.T*J*B==-J and B.T*J==J*B
a,b = Matrix(symbols('a:4')),Matrix(symbols('b:4'))
assert expand((a.T*J*B*a)[0])==0
u,v = Y*a,Y*b
A,D,S = (a.T*metric*a)[0],(b.T*metric*b)[0],(a.T*metric*b)[0]
R = A+D
quarter = sum((x*x+y*y)**2 for x,y in zip(u,v))/4
assert expand(quarter-R*R/2-(A-D)**2/4-S**2)==0
# Analytic positive symplectic square root, without a numerical basis fit.
root = (metric+eye(4))/sqrt(2+2*sqrt(2))
assert (root**2-metric).applyfunc(lambda x:x.simplify())==Matrix.zeros(4)
assert (root*J*root-J).applyfunc(lambda x:x.simplify())==Matrix.zeros(4)
Y0 = np.array((Y*(-J*root*J)).tolist(),float)
w = float(omega)
np.testing.assert_allclose(Y0.T@Y0,w*np.eye(4),atol=2e-14)
# Rotation comparison in the actual orthonormal canonical frame.
for r in read(353,'axes'):
    t = Matrix(4,4,list(map(int,r['quaternion_matrix'].split())))
    t0 = root*t*(-J*root*J)
    assert (t0.T+t0).applyfunc(lambda x:x.simplify())==Matrix.zeros(4)
    assert (t0*J-J*t0).applyfunc(lambda x:x.simplify())==Matrix.zeros(4)
    assert (t0*J).trace().simplify()==0

# Oscillator rows ordered by copy and then by spin index.
def occupations(n,k=4):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in occupations(n-i,k-1):
                yield (i,)+rest


def numerical(depth):
    labels = [state for n in range(depth+1) for state in occupations(n)]
    idx = {t:i for i,t in enumerate(labels)}
    d = len(idx)
    unit = sp.eye(d,format='csr',dtype=complex)
    cutoff = comb(depth,4)
    def annihilation(k):
        rows,cols,data = [],[],[]
        for col,t in enumerate(labels):
            if t[k]:
                prev = list(t)
                prev[k] -= 1
                rows.append(idx[tuple(prev)])
                cols.append(col)
                data.append(np.sqrt(t[k]))
        return sp.csr_matrix((data,(rows,cols)),shape=(d,d),dtype=complex)
    f = [annihilation(k) for k in range(4)]
    z = [op for t in f for op in ((t+t.getH())/np.sqrt(2),(t-t.getH())/(1j*np.sqrt(2)))]
    number = sum(t.getH()@t for t in f)
    def spins(pairs):
        plus = sum(f[i].getH()@f[j] for i,j in pairs)
        minus = plus.getH()
        sx,sy,sz = (plus+minus)/2,(plus-minus)/(2j),(plus@minus-minus@plus)/2
        return sy, sx@sx+sy@sy+sz@sz
    sy,copy2 = spins([(0,2),(1,3)])
    _,spin2 = spins([(0,1),(2,3)])
    charge = -2*sy
    def error(t):
        return float(np.max(np.abs(t[:,:cutoff].toarray())))
    qraw = -sum(float(J[i,j])*z[i]@z[4+j] for i,j in product(range(4),repeat=2))
    assert error(qraw-charge)<1e-12
    h2,h4 = 0,0
    for row in Y0:
        l,r = (sum(x*y for x,y in zip(row,z[start:start+4])) for start in [0,4])
        total = l@l+r@r
        h2 += total/2
        h4 += total@total/4
    expected = 2*(number+2*unit)@(number+2*unit)+4*unit+4*copy2-charge@charge
    errors = [error(h2-w*(number+2*unit)),error(h4-expected),error(copy2-spin2),
              error(charge@h4-h4@charge),error(spin2@h4-h4@spin2)]
    assert max(errors)<1e-9
    for sign in [1,-1]:
        for i in range(2):
            op = (f[i].getH()-sign*1j*f[2+i].getH())/np.sqrt(2)
            assert error(charge@op-op@charge-sign*op)<1e-12
            assert np.isclose(np.linalg.norm((op@op)[:,0].toarray())**2,2)
            assert np.isclose((op.getH()@op)[0,0],1)
            assert error(h2@op-op@h2-w*op)<1e-11
    # Compare every eigenvalue in complete input shells with the formula.
    # Include the target charge and Casimir through independent commuting tags.
    for n in range(depth-3):
        ii = [i for i,t in enumerate(labels) if sum(t)==n]
        tagged = (h2+h4+.113*charge+.017*spin2)[ii,:][:,ii].toarray()
        observed = np.linalg.eigvalsh(tagged)
        prediction = []
        for twoj in range(n,-1,-2):
            j = twoj/2
            for q in range(-twoj,twoj+1,2):
                value = w*(n+2)+2*(n+2)**2+4+4*j*(j+1)-q*q
                prediction += [value+.113*q+.017*j*(j+1)]*(twoj+1)
        residual = max(abs(observed-sorted(prediction)))
        assert residual<1e-9
        yield [depth,n,len(ii),*errors,residual]


checks = [row for d in [8,10] for row in numerical(d)]
save(out,'oscillator','depth shell dimension H2_error H4_error spin_error charge_comm spin_comm eigen_error',checks)
print('max residual',np.max(np.array(checks)[:,3:],axis=0))
levels = []
for q in range(-6,7):
    n = abs(q)
    flat = w*n
    shared = (w+10)*n+2*n*n
    levels.append([q,n,n/2,n+1,(-1)**n,flat,shared,shared/(w+12),n*n/2,n*n])
save(out,'floors','q min_N spin degeneracy full_turn free_gap shared_gap shared_ratio interval_gap interval_ratio',levels)
# Dressed shift control. The map from occupation difference to a profile is supplied.
decoders = []
for cells,shift in product([4001,8001],[-1.25,.25,1.25]):
    y = np.linspace(-7,7,cells)
    k = profile(y-shift,'plus')-profile(y,'plus')
    for q,scale in product(range(-2,3),[1,-1,2]):
        outq = decode(y,scale*q*k,shift)
        assert abs(outq-scale*q)<1e-10
        decoders.append([cells,shift,q,scale,outq])
save(out,'assigned','cells shift copy_charge supplied_scale decoded',decoders)
# Constant background temporal probe and prescribed Gauss response.
rows = []
for q,c in product([-1,0,1],[0.,.5,1.,2.]):
    e0 = (w+10)*abs(q)+2*q*q
    step = .125
    slope = ((e0-step*c*q)-(e0+step*c*q))/(2*step)
    assert abs(slope+c*q)<1e-12
    rows.append([q,c,e0,slope,c*q,c*c*q*q/(4*np.pi)])
save(out,'source','q supplied_vertex gap temporal_derivative assigned_flux rationalised_strength',rows)
print('second gap ratio',levels[8][7])

# Additional transport control. Compare Hamiltonian rates with a link twist.
from sympy import cos, sin, diff
p,r = Matrix(symbols('p:4')),Matrix(symbols('r:4'))
theta,kappa = symbols('theta kappa')
def norm2(t):
    return (t.T*metric*t)[0]


link = kappa*(norm2(a-cos(theta)*p-sin(theta)*r)
              +norm2(b+sin(theta)*p-cos(theta)*r))/2
untwisted = link.subs(theta,0)
current = diff(link,theta).subs(theta,0)
for left,right,orientation in [(a,b,1),(p,r,-1)]:
    moment = -(left.T*J*right)[0]
    rate = sum((Matrix([moment]).jacobian(t)*J*
                Matrix([untwisted]).jacobian(t).T)[0] for t in (left,right))
    assert expand(rate-orientation*current)==0
assert expand(current-kappa*(b.T*metric*p-a.T*metric*r)[0])==0
print('link current and continuity verified')
