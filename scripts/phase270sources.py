"""Check source orientations in the nonzero uniform plaquette background."""
from phase270base import Space,links,P,save,root
from scipy.sparse.linalg import eigsh
import numpy as np
old=np.loadtxt(root/'cube.csv',delimiter=',',skiprows=1)
rows=[]
positions=np.array([[x,y,z] for x in [0,1] for y,z in [(0,0),(0,1),(1,1),(1,0)]])
areas=np.array([np.cross(positions[i],positions[j])/2 for i,j in links])
axis=(P@areas).sum(0)/2
assert np.all(abs(axis)==1)
for start,end in [(0,4),(0,5),(0,7),(0,6),(3,5)]:
    dx=positions[end]-positions[start]
    d=int(dx@dx)
    ext=np.eye(8,dtype=int)[start]-np.eye(8,dtype=int)[end]
    A=Space(links,P,ext)
    for step in [1,2]:
        theta=step*np.pi/4
        H=A.matrix(1,theta*(A.h<6))
        w,R=eigsh(H,k=1,which='SA',v0=A.v,tol=1e-11)
        residual=np.linalg.norm(H@R[:,0]-w[0]*R[:,0])
        assert residual<1e-9
        def energy(x):return old[(old[:,0]==x)&(old[:,1]==1)&(old[:,2]==step),3][0]
        if (start,end) in [(0,4),(0,5),(0,6)]:assert abs(w[0]-energy(d))<1e-9
        rows.append([start,end,d,abs(dx@axis),step,w[0]-energy(0),residual])
save('orientations','start,end,d,axisProjection,step,relative,residual',rows)
print(np.array(rows)[:,:6])
