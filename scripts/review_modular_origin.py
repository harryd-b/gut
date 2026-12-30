"""Two exact tests of what is recoverable from the archived modular data."""
from pathlib import Path
import csv
import io
import subprocess
import sympy as s
import numpy as np
from math import comb

root = Path(__file__).resolve().parents[1]
out = root/'reviews'/'through365'
out.mkdir(parents=True,exist_ok=True)
snapshot = '78e42a2'
raw = subprocess.check_output(['git','show',snapshot+':data/phase125/Amax.npz'],cwd=root)
with np.load(io.BytesIO(raw)) as d:
    x = d['readings'][d['blocks']==0].astype(int)
    X = s.Matrix(x[np.argsort(x%2@[8,4,2,1])].tolist())
    J = s.Matrix(d['omega'].astype(int).tolist())


def save(name,header,rows):
    with (out/name).open('w',newline='',encoding='utf8') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


# Signed 350/351b packet realization on a common vacuum interval.
O = X*J*X.T
w = s.sqrt(18)
P = -O**2/18
assert P**2==P and P.rank()==4 and P*O==O
Q = s.sqrt(w/2)*P
T = -O/s.sqrt(2*w)
assert (Q*T.T-T*Q.T-O).applyfunc(s.simplify)==s.zeros(12)
assert (w*(Q*Q.T+T*T.T)+O**2).applyfunc(s.simplify)==s.zeros(12)
# Compact packet pairs of identical shape on disjoint translates. Pick d
# longer than twice their width. At integer multiples of d only exact
# coincidences contribute. A and B have identical germs at shift zero.
pos = [0,1]+list(range(4,32,3))
assert len(pos)==12
def lag(offsets,k):
    paired = s.Matrix(12,12,lambda i,j:int(offsets[i]+k==offsets[j]))
    return (Q*paired*T.T-T*paired*Q.T).applyfunc(s.simplify)


rows = []
for k in (0,1,2,3,4,32,64):
    left,right = [lag(offsets,k) for offsets in (pos,[2*i for i in pos])]
    if k==0:
        assert left==right==O
    if k==1:
        assert left!=right and right==s.zeros(12)
    if k==4:
        assert left[0,1]==s.Rational(1,6) and right==s.zeros(12)
        assert (left-right).norm()**2==1
    if k==64:
        assert left==right==s.zeros(12)
    rows.append([k,left.norm()**2,right.norm()**2,(left-right).norm()**2,
                 *[m[0,1] for m in (left,right)]])
print('lag, norms squared, difference squared, entries',rows)
save('modular-lags.csv','lag_in_d A_squared B_squared difference_squared A_01 B_01',rows)

# Canonical four-carrier realization. A pure covariance is not a faithful
# density on the full two-mode oscillator algebra.
M = (X*J).T*(X*J)/w
assert M*J*M==J and M.is_positive_definite
assert ((X*J)*M.inv()*(X*J).T+O**2/w).applyfunc(s.simplify)==s.zeros(12)
assert (J*M.inv())**2==-s.eye(4)

# Same CCR, same observables, different faithful states. Shell n of two
# modes has n+1 states. Differences have finite support, so exact moment
# comparisons need no Hilbert-space cutoff.
def weight(n,shift):
    return s.Rational(1,2**(n+2))+shift*(-1)**n*comb(5,n)/s.Integer(n+1)


delta = s.Rational(1,1024)
states = (0,delta)
ratios = []
for n in range(7):
    vals = [weight(n,m) for m in states]
    gaps = [s.factor(weight(n,m)/weight(n+1,m)) for m in states]
    assert all(v>0 for v in vals) and min(gaps)>1
    ratios.append([n,*vals,*gaps,*[float(s.log(v)) for v in gaps]])
assert ratios[0][4]!=2 and ratios[-1][4]==2
save('modular-states.csv','shell p_A p_B ratio_A ratio_B gap_A gap_B',ratios)
print('shells',ratios)
# Uniform shell mean of (a1^dagger)^r a1^r (a2^dagger)^s a2^s.
checks = []
for order in range(6):
    for r in range(order+1):
        m = order-r
        change = 0
        for n in range(6):
            trace = sum(s.ff(i,r)*s.ff(n-i,m) for i in range(n+1))
            assert trace==s.factorial(r)*s.factorial(m)*comb(n+1,order+1)
            change += trace*(weight(n,delta)-weight(n,0))
        assert (change==0)==(order<5)
        checks.append([2*order,r,m,change])
print('first changed moments',checks[-6:])
save('modular-moments.csv','degree first_mode_pairs second_mode_pairs B_minus_A',checks)
