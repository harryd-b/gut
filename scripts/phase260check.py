"""Check projection control by inverting the oscillator precision matrix."""
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data'/'phase260'
def data(name):
    return np.loadtxt(root/(name+'.csv'),skiprows=1,delimiter=',')

for L,g,T,k,w,e,_,_ in data('projection'):
    # Compose exact four-time-unit kernels, adding Gaussian trial endpoints.
    n=int(T/4)+1
    Q=np.zeros((n,n))
    Q[0,0]=Q[-1,-1]=.35*k*k
    block=w/np.sinh(4*w)*np.array([[np.cosh(4*w),-1],[-1,np.cosh(4*w)]])
    for j in range(n-1):
        Q[j:j+2,j:j+2]+=block
    C=np.linalg.inv(Q)
    h=n//2
    np.testing.assert_allclose(np.log(C[h,h]/C[h-1,h+1])/8,e,atol=1e-10,rtol=0)

a=data('static')
for L in (4,6,8,10):
    for i in range(16):
        r=a[(a[:,0]==L)&(a[:,1]==i)]
        np.testing.assert_allclose(r[:,4].sum(),r[0,2],rtol=1e-9)
        assert np.all((r[:,5]>=r[:,4]*r[:,3])&(r[:,5]<=3*L**3*r[:,4]))
p=data('powers')
assert np.all((p[:,3]>0)&(p[:,3]<=1))
assert np.isfinite(p[p[:,4]==1]).all()
assert np.all(data('pairs')[:,4]<data('pairs')[:,6])
print('Projection, sector normalization, precision and population checks passed.')
