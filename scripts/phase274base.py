import numpy as np
from scipy.sparse.linalg import cg,LinearOperator,eigsh
from phase273base import root as previous,strip
root=previous.parent/'phase274'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.15g')

def lowest(H,start=None):
    if start is None:start=np.random.default_rng(274).normal(size=H.shape[0])
    w,V=eigsh(H,which='SA',k=1,v0=start,tol=1e-11)
    v=V[:,0]
    assert np.linalg.norm(H@v-w[0]*v)<1e-9
    return w[0],v

def solve(H,E,b,v=None):
    def mv(x):
        y=H@x-E*x
        if v is not None:y+=v*np.vdot(v,x)
        return y
    K=LinearOperator(H.shape,matvec=mv,dtype=H.dtype)
    x,info=cg(K,b,rtol=1e-10,atol=1e-13)
    err=np.linalg.norm(K@x-b)
    assert info==0 and err<1e-8
    return x,err
