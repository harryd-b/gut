"""Connected energy in a screened, open cube."""
from phase271base import Space,links,P,parts,curvature,projected,save
from scipy.sparse.linalg import eigsh
import numpy as np
rows=[]
values={}
for i,j in [(-1,-1),(0,-1),(-1,6),(0,4),(0,5),(0,7),(0,6),(3,5)]:
    e=np.eye(8,dtype=int)
    s=(e[i] if i>=0 else 0)-(e[j] if j>=0 else 0)
    A=Space(links,P,s)
    H,moves=parts(A)
    pos=np.array([(x,y,z) for x in (0,1) for y,z in [(0,0),(0,1),(1,1),(1,0)]])
    d=-1 if min(i,j)<0 else int(abs(pos[i]-pos[j]).sum())
    key='vac' if max(i,j)<0 else 'single' if d<0 else d
    def record(g,step,x,err):
        label=(key,g,step)
        if label in values:assert abs(values[label]-x)<1e-9
        values[label]=x
        c=x-2*values['single',g,step]+values['vac',g,step] if d>0 else 0
        rows.append([i,j,d,len(A.v),g,step,x,c,err])
    for g in [.25,1,4]:
        direct,reduction,k,err=curvature(H,moves,A.v,g)
        record(g,0,k,err)
    record(-1,0,direct,0)
    for step in [1,2]:
        M=projected(H,moves,step*np.pi/4)
        w,V=eigsh(M,k=1,which='SA',v0=A.v,tol=1e-11)
        err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
        assert err<1e-9
        record(-1,step,w[0],err)
    print(i,j,rows[-1],flush=True)
save('cube','start,end,d,states,g,step,value,connected,residual',rows)
