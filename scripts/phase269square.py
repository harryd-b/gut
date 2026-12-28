"""Complete finite plaquette spectra, including dark states."""
import numpy as np
from itertools import product
from pathlib import Path
from scipy.linalg import expm
root=Path(__file__).resolve().parents[1]/'data'/'phase269'
rows=[]
for arm,y,r in [(0,0,0),(1,.125,1),(2,.5,1),(3,.5,.25),(4,1,1)]:
    A=np.array(list(product([-1,0,1],repeat=4)))
    q=A-np.roll(A,1,axis=1)
    N=(q*q).sum(1)
    good=(abs(q).max(1)<=1)&((N==2) if arm==4 else ((N==0) if arm==0 else True))
    F=A[good];Q=q[good]
    p=np.exp2(-(F*F).sum(1).astype(float))*float(y)**N[good]
    v=np.sqrt(p/p.sum())
    # Identify edges by pairwise differences independently of the cube builder.
    diff=F[None,:,:]-F[:,None,:]
    single=(abs(diff).sum(2)==1)
    loop=(np.all(diff==1,axis=2)|np.all(diff==-1,axis=2))
    R=(r*single+loop)*np.minimum(1,p[None,:]/p[:,None])
    M=R-np.diag(R.sum(1))
    H=-v[:,None]*M/v[None,:]
    assert np.max(abs(H-H.T))<1e-12
    w,Y=np.linalg.eigh(H)
    assert w[0]>-1e-12
    # Charge, electric, sine and link-current norms seen by each eigenspace.
    U=np.all(diff==1,axis=2).astype(float).T
    X=np.column_stack([v*F[:,0],v*Q[:,0],(U-U.T)@v/2,v*((R*single)@(F[:,0])-F[:,0]*(R*single).sum(1))])
    C=Y.T@X
    for t in [.5,2]:
        expected=C.T@(np.exp(-t*w)[:,None]*C)
        direct=(v[:,None]*X).T@expm(t*M)@(X/v[:,None])
        assert np.max(abs(expected-direct))<1e-12
    count=0
    for e in np.unique(w.round(9)):
        mask=w.round(9)==e
        rows.append([arm,len(F),e,mask.sum(),*(C[mask]**2).sum(0)])
        count+=mask.sum()
    assert count==len(F)
    print(arm,count,w[:3])
np.savetxt(root/'square.csv',rows,delimiter=',',header='arm,dimension,E,multiplicity,flux,charge,loop,current',comments='',fmt='%.13g')
