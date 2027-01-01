"""Conditional entropy saturation on the Phase 258 unit cube, k_B=1."""
import numpy as np
from pathlib import Path
from scipy.optimize import brentq
from phase258ac import basis,parent
root=Path(__file__).resolve().parents[1]/'data'/'phase262'

def block(d):
    F,edges=basis(2,0,d)
    n=(F**2).sum(1)
    return parent(n,edges,2)[0].toarray(),np.diag(n/2)

def levels(A,z):
    return np.linalg.eigvalsh(A[0]+z*A[1])

def entropy(e,T):
    x=(e-e[0])/T
    w=np.exp(-x)
    return np.log(w.sum())+w@x/w.sum()

vac=block(0)
pair=block(1)
rows=[]
for z in [0,.0005,.0025,.01,.025,.1,.25,1,4]:
    e=levels(vac,z)
    gap=e[1]-e[0]
    cost=levels(pair,z)[0]-e[0]
    assert gap>0
    for target in [.75,1.5,3.]:
        T=brentq(lambda T:entropy(e,T)-target,1e-6,1e4,xtol=1e-13)
        assert abs(entropy(e,T)-target)<1e-10
        assert abs(entropy(e/gap,T/gap)-target)<1e-10
        rows.append([z,target,T,entropy(e,T),gap,cost,cost/gap,T/gap])
np.savetxt(root/'entropy.csv',rows,delimiter=',',comments='',fmt='%.12g',
           header='z,target,T,S,gap,pair_cost,pair_per_gap,T_per_gap')
print(np.round(rows[1::3],7))

# Additional hypothesis only. Extrapolate the bulk thermal relation
# to this finite cube and vary both the face assignment and g/z.
v=.5895756573
coeff=np.loadtxt(root/'combined.csv',delimiter=',',skiprows=1)[0,2]
tests=[]
for g in [1.,coeff]:
    def imposed(z):
        return entropy(levels(vac,z),v*g*z)
    grid=np.geomspace(1e-4,1e4,161)
    S=np.array([imposed(z) for z in grid])
    for target in [.75,1.5,3.]:
        roots=[brentq(lambda z:imposed(z)-target,a,b) for a,b,x,y in
               zip(grid,grid[1:],S,S[1:]) if (x-target)*(y-target)<0]
        tests.append([g,target,S[0],S[-1],len(roots),roots[0] if roots else np.nan,imposed(.025)])
np.savetxt(root/'imposed.csv',tests,delimiter=',',comments='',fmt='%.12g',
           header='g_over_z,target,S_min_z,S_max_z,crossings,first_z,S_at_025')
print(np.round(tests,7))
