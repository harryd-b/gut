"""Cube graph Green function, fixed-edge controls and same-sign holdout."""
from phase272base import previous,read,save
from phase271base import Space,links,P,parts,curvature,joint
from scipy.sparse.linalg import eigsh
import numpy as np
I=np.eye(8,dtype=int)
D=np.array([I[i]-I[j] for i,j in links])
lap=D.T@D
G=np.linalg.pinv(lap)
np.testing.assert_allclose(lap@G,I-1/8,atol=1e-12)
ends=[4,5,6]
green=-G[0,ends]
def ratio(v):
    a,b=np.diff(v)
    return a/b
assert abs(ratio(green)-2)<1e-12
finite=read('finite',previous)
cube=read('cube',previous)
old=finite['connected'][2:]
profiles=[]
def profile(g,step,v):
    R=ratio(v)
    mu=2*(R-2)
    amp,offset=np.polyfit(green,v,1)
    miss=v[1]-np.interp(green[1],green[::2],v[::2])
    scale=constant=np.nan
    if mu>0:
        z=-np.linalg.inv(lap+mu*I)[0,ends]
        scale,constant=np.polyfit(z,v,1)
        np.testing.assert_allclose(v,scale*z+constant,atol=1e-11)
    profiles.append([g,step,*v,R,mu,scale,constant,amp,offset,miss])
profile(1,1,old)
for g in [.25,1,4,-1]:
    for step in ([0,1,2] if g==-1 else [0]):
        a=cube[(cube['g']==g)&(cube['step']==step)&(cube['start']==0)]
        v=np.array([a['connected'][a['end']==j][0] for j in ends])
        profile(g,step,v)
save('profiles','g,step,V1,V2,V3,ratio,mu,screenScale,screenOffset,bareScale,bareOffset,middleError',profiles)
print(profiles[0],flush=True)
rows=[]
rng=np.random.default_rng(272)
for caps in [0,1]:
    faces=P if caps else P[1:5]
    for j in (ends if caps else [-1,0,1,4,2,5,6]):
        s=I[0]+I[j] if caps else (0 if j==-1 else I[0] if j==0 else I[0]-I[j])
        A=Space(links,faces,s)
        H,T=parts(A)
        k=curvature(H,T,A.v,1)[2]
        M=joint(H,T,np.pi/4,1)
        start=rng.normal(size=M.shape[0])*1e-5
        start[:len(A.v)]+=A.v
        w,V=eigsh(M,k=1,which='SA',ncv=14,tol=1e-9,v0=start)
        err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
        assert err<1e-8
        if caps:
            ck=cube[(cube['g']==1)&(cube['step']==0)]['value']
            correction=ck[0]-2*ck[1],finite['E'][0]-2*finite['E'][1]
        elif j>0:
            correction=np.array(rows[0][3:5])-2*np.array(rows[1][3:5])
        c=np.array([k,w[0]])+correction if j>0 else [0,0]
        rows.append([caps,j,M.shape[0],k,w[0],*c,err])
        print(rows[-1],flush=True)
        del M,V
save('controls','caps,end,states,k,E,connectedK,connectedE,residual',rows)
