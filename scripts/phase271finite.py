"""Additional finite-angle, finite-g check with all 64 face configurations."""
from phase271base import Space,links,P,parts,joint,save
import numpy as np
from scipy.sparse.linalg import eigsh

rows=[]
e=np.eye(8,dtype=int)
for d,s in enumerate([0,e[0],e[0]-e[4],e[0]-e[5],e[0]-e[6]]):
    A=Space(links,P,s)
    M=joint(*parts(A),np.pi/4,1)
    start=np.random.default_rng(271).normal(size=M.shape[0])*1e-5
    start[:len(A.v)]+=A.v
    w,V=eigsh(M,k=1,which='SA',ncv=14,tol=1e-9,v0=start)
    err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
    assert err<1e-8
    c=w[0]-2*rows[1][2]+rows[0][2] if d>=2 else 0
    rows.append([d-1,M.shape[0],w[0],c,err])
    print(rows[-1],flush=True)
    del M,V
save('finite','d,states,E,connected,residual',rows)
