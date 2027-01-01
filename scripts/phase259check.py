"""Independent small open cube test of the path formula against Hermitian evolution."""
import numpy as np
from scipy.linalg import expm
from phase258ac import basis,parent

for d in (0,1):
    f,pairs=basis(2,0,d)
    n=np.abs(f).sum(1)
    H,psi=parent(n,pairs,2)
    Q=np.zeros(H.shape)
    for i,j in pairs.T:
        Q[i,j]=min(1.,2.**float(n[i]-n[j]))
        Q[j,i]=min(1.,2.**float(n[j]-n[i]))
    Q-=np.diag(Q.sum(1))
    for z in (0,.01,.025):
        V=np.diag(z*n/2)
        B=Q-V
        A=-H.toarray()-V
        for t in (4,8):
            np.testing.assert_allclose(psi**2@expm(t*B)@np.ones(len(n)),psi@expm(t*A)@psi,atol=1e-12,rtol=0)
        O=np.diag(f[:,0]-f[:,2])
        for lag in (0,1,2,4,6):
            left=4-lag//2
            def corr(M):
                return expm(left*M)@O@expm(lag*M)@O@expm((8-left-lag)*M)
            np.testing.assert_allclose(psi**2@corr(B)@np.ones(len(n)),psi@corr(A)@psi,atol=1e-12,rtol=0)
print('Cube path identities verified')
