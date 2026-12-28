"""Independent consistency checks for the saved phase tables."""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'/'phase262'
def read(name):
    return np.loadtxt(root/(name+'.csv'),skiprows=1,delimiter=',')

for name in ['paths','confirm','cube','static']:
    assert np.isfinite(read(name)).all()
r=read('static')
for L in (6,8,10,12):
    for j in range(32):
        a=r[(r[:,0]==L)&(r[:,1]==j)]
        np.testing.assert_allclose(a[:,4].sum(),a[0,2],rtol=1e-10)
p=read('paths')
assert len(p)==16*4*4*(48+24+12+6)
assert (p[p[:,1]==0,6]==0).all()
m=read('modes')
assert len(m)==64
assert np.array_equal(m[:,7].astype(bool),(m[:,5]>=.1)&(m[:,6]<=.25))
assert np.isnan(m[m[:,7]==0,8:]).all()
x=read('confirm')
est=[]
for z in [0,.025]:
    a=x[x[:,0]==z]
    w=np.exp(a[:,3]-a[:,3].max())
    c=w@a[:,4:]/w.sum()
    est.append(np.log(c[0]/c[2])/4)
np.testing.assert_allclose(read('prediction')[:,1],est[1]-est[0],atol=1e-11)
# Rebuild Gibbs states by direct matrix exponentiation.
F,edges=basis(2,0,0)
n=(F**2).sum(1)
H=parent(n,edges,2)[0].toarray()
for z,target,T,*_ in read('entropy'):
    M=H+np.diag(z*n/2)
    rho=expm(-M/T)
    rho/=rho.trace()
    eig=np.linalg.eigvalsh(rho)
    assert eig.min()>-1e-12
    eig=eig[eig>0]
    assert abs(-eig@np.log(eig)-target)<1e-9
    assert np.linalg.norm(M@rho-rho@M)<1e-10
print('Static normalization, population gates, fresh response and Gibbs checks passed.')
