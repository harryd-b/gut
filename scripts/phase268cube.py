"""All neutral cube states under rotations, inversion and flux reversal."""
from itertools import permutations,product
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from phase258ac import basis,parent
root=Path(__file__).resolve().parents[1]/'data'/'phase268'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
F,pairs=basis(2,0,0)
n=(F**2).sum(1)
H,v=parent(n,pairs,2);H=H.toarray()
N=len(v)
states={tuple(f):j for j,f in enumerate(F)}
corners=np.array([[x,y,z] for x in [-1,1] for y,z in [(-1,-1),(-1,1),(1,1),(1,-1)]])
links=[(j,(j+1)%4) for j in range(4)]+[(j,j+4) for j in range(4)]+[(j+4,4+(j+1)%4) for j in range(4)]
def action(R,sign=1):
    image=[np.flatnonzero(np.all(corners==R@p,axis=1))[0] for p in corners]
    B=np.zeros_like(F)
    for k,(i,j) in enumerate(links):
        s,t=image[i],image[j]
        if (s,t) in links:B[:,links.index((s,t))]=sign*F[:,k]
        else:B[:,links.index((t,s))]=-sign*F[:,k]
    ids=[states[tuple(f)] for f in B]
    assert len(set(ids))==N and np.allclose(H[np.ix_(ids,ids)],H)
    return np.eye(N)[:,ids]
I=np.eye(N)
C=action(np.eye(3),-1)
P=action(-np.eye(3))
# class order: identity, 120, half turn edge, quarter, half turn face.
chars=np.array([[1,1,1,1,1],[1,1,-1,-1,1],[2,-1,0,0,2],[3,0,-1,1,-1],[3,0,1,-1,-1]])
classes=np.zeros((5,N,N));counts=np.zeros(5)
for axes in permutations(range(3)):
    for s in product([-1,1],repeat=3):
        R=np.eye(3,dtype=int)[list(axes)]*np.array(s)
        if np.linalg.det(R)<0:continue
        g={3:0,0:1,1:3,-1:4 if axes==(0,1,2) else 2}[np.trace(R)]
        U=action(R)
        assert np.allclose(U@C,C@U) and np.allclose(U@P,P@U)
        if g==3:np.testing.assert_allclose(np.linalg.matrix_power(U,4),I)
        classes[g]+=U;counts[g]+=1
assert np.array_equal(counts,[1,8,6,6,3])
rows=[];total=np.zeros_like(I)
for j,ch in enumerate(chars):
    for p,c in product([1,-1],repeat=2):
        Q=(ch@classes.reshape(5,-1)).reshape(N,N)*ch[0]/24@(I+p*P)@(I+c*C)/4
        np.testing.assert_allclose(Q@Q,Q,atol=1e-12)
        np.testing.assert_allclose(Q@H,H@Q,atol=1e-12)
        total+=Q
        w,Y=np.linalg.eigh(Q)
        R=Y[:,w>.5]
        for u in [0,.025,.25]:
            eig=np.linalg.eigvalsh(R.T@(H+np.diag(u*n/2))@R)
            for e in np.unique(eig.round(9)):
                mult=np.count_nonzero(eig.round(9)==e)
                assert mult%ch[0]==0
                rows.append([j,p,c,u,e,mult,mult//ch[0]])
np.testing.assert_allclose(total,I,atol=1e-12)
save('irreps','irrep,parity,reversal,u,E,dimension,copies',rows)
w,R=np.linalg.eigh(H)
x=F[:,4].astype(float)
y=n-v**2@n
assert abs((x*v)@(y*v))<1e-12
data=[]
for t in [0,.25,.5,1,2,4,8]:
    U=(R*np.exp(-1j*t*w))@R.T
    assert np.max(abs(U-expm(-1j*t*H)))<1e-11
    # Retarded linear response up to sign. Two scalar/vector insertions
    # can also test a nonlinear matrix element allowed by flux reversal.
    xx=(x*v)@U@(x*v)
    xy=(x*v)@U@(y*v)
    yy=(y*v)@U@(y*v)
    xxy=(x*v)@U@(x*y*v)
    assert abs(xy)<1e-11
    data.append([t,xx.real,xx.imag,yy.real,yy.imag,abs(xy),xxy.real,xxy.imag])
save('realtime','t,ReDD,ImDD,ReNN,ImNN,absDN,ReD_DN,ImD_DN',data)
print('neutral',sorted([r for r in rows if r[3]==0],key=lambda r:r[4])[:5])
print('ground',np.array(data)[:2])
# Direct sum charge sectors: D and shifts are block diagonal. Compare
# normalized scalar response and complementary charge patterns explicitly.
charged=[]
for d in [0,1]:
    A,edges=basis(2,0,d)
    occ=(A**2).sum(1)
    G,psi=parent(occ,edges,2)
    for u in [0,.025,.25]:
        e,Y=np.linalg.eigh(G.toarray()+np.diag(u*occ/2))
        pi=Y[:,0]**2
        if d==0:assert abs(e[0]-min(r[4] for r in rows if r[3]==u))<1e-8
        charged.append([d,u,e[0],pi@occ,pi@A[:,4],pi@(A[:,4]**2)])
save('sources','pair,u,E,occupation,edgeFlux,edgePower',charged)
