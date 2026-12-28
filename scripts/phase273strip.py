"""All open-strip source sectors at fixed dynamics."""
from phase273base import strip,save
from phase271base import Space,parts,curvature,joint
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import connected_components
from concurrent.futures import ProcessPoolExecutor
import numpy as np

def solve(pair):
    j,sign=pair
    I=np.eye(10,dtype=int)
    s=(I[0]+sign*I[j]) if sign else (0 if j<0 else I[j])
    A=Space(*strip(),s)
    H,T=parts(A)
    assert connected_components(H,return_labels=False)==1
    direct,_,k,res=curvature(H,T,A.v,1)
    M=joint(H,T,np.pi/4,1)
    start=np.random.default_rng(273).normal(size=M.shape[0])*1e-5
    start[:len(A.v)]+=A.v
    w,V=eigsh(M,k=1,which='SA',ncv=16,tol=2e-10,v0=start)
    err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
    assert err<1e-8 and w[0]>0
    return [j,sign,len(start),direct,k,w[0],max(res,err)]

if __name__=='__main__':
    jobs=[(j,0) for j in [-1,0,2,4]]+[(j,s) for j in range(1,10) for s in [-1,1]]
    rows=[]
    with ProcessPoolExecutor(max_workers=3) as pool:
        for row in pool.map(solve,jobs):
            print(row,flush=True)
            rows.append(row)
            save('strip','end,sign,states,fastK,k,E,residual',rows)
