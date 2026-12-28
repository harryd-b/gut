"""Conditional microscopic completions and independent mixing controls."""
from itertools import product,combinations
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from phase258ac import basis,parent
root=Path(__file__).resolve().parents[1]/'data'/'phase268'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
# One independent bit in every link record. Compress only the residual
# multiplicities 1,2,1. A conditional model on a line of parallel links.
rings=[];transfer=[];direct=[]
for L in [4,6,8,10,12,14]:
    B=[sum(1<<j for j in c) for c in combinations(range(L),L//2)]
    index={x:i for i,x in enumerate(B)}
    z=np.array([[2*((x>>j)&1)-1 for j in range(L)] for x in B])
    i=[];j=[]
    for a,x in enumerate(B):
        for p in range(L):
            q=(p+1)%L
            if z[a,p]!=z[a,q]:
                i.append(a);j.append(index[x^(1<<p)^(1<<q)])
    M=coo_matrix((-np.ones(len(i)),(i,j)),shape=(len(B),len(B))).tocsr()
    assert (M-M.T).nnz==0
    k=2*np.sin(np.pi/L)
    d=z@np.exp(2j*np.pi*np.arange(L)/L)/np.sqrt(L)
    for kind in [0,1]:
        H=M.copy()
        if kind==0:H.setdiag(-M.sum(axis=1).A1)
        w,Y=eigsh(H,k=1,which='SA',v0=np.random.default_rng(268).normal(size=len(B)),tol=1e-12)
        v=Y[:,0]
        a=d*v
        assert abs(v@a)<1e-10
        E=np.vdot(a,H@a).real/np.vdot(a,a).real-w[0]
        err=np.linalg.norm(H@a-(E+w[0])*a)/np.linalg.norm(a)
        assert err<1e-9 and abs(E-(k*k if kind==0 else 2*k))<1e-9
        for scale in [.5,1,2]:
            rings.append([L,kind,scale,k,scale*E,scale*E/k,err,np.sum(v**4)])
        if kind==1:
            S=np.vdot(a,a).real
            occ=(z==1).nonzero()[1].reshape(len(B),L//2)
            levels=2*np.pi*(np.arange(L//2)-(L//2-1)/2)/L
            def det(q):
                return np.linalg.det(np.exp(1j*occ[:,:,None]*q)/np.sqrt(L))
            assert abs(abs(np.vdot(det(levels),v))-1)<1e-10
            levels[-1]+=2*np.pi/L
            assert abs(abs(np.vdot(det(levels),a))-2/np.sqrt(L))<1e-10
            assert abs(S-4/L)<1e-10
            for theta in [0,np.pi/8,np.pi/4,np.pi/2]:
                residue=(np.cos(theta)*np.sin(theta)*k)**2*S
                transfer.append([L,k,E,theta,S,residue,residue/k**3,0])
            if L==4:small=(z,v,a/np.sqrt(S),E,M,w[0])
save('rings','L,kind,scale,k,E,E_k,residual,participationInverse',rings)
save('transfer','L,k,E,theta,densityPower,loopWeightPerC2,scaledWeight,electricWeight',transfer)
# Directly act on 48,273 flux states times 6 label configurations.
# One ribbon between successive slices is enough to check the local formula.
z,g,h,E,M,w0=small
F,edges=basis(4,0,0)
H,v=parent((F**2).sum(1),edges,2)
i,j=edges
for theta in [0,np.pi/8,np.pi/4,np.pi/2]:
    W=np.exp(1j*theta*(F[:,::8]@z.T))
    ground=W*v[:,None]*g
    excited=W*v[:,None]*h
    bare=W.conj()*excited
    err=np.linalg.norm(W*(H@bare+(M@bare.T).T-w0*bare)-E*excited)
    assert err<1e-10
    for r in range(3):
        move=np.zeros(F.shape[1],int)
        move[8*r+np.array([0,5,8,4])]=[1,1,-1,-1]
        take=np.all(F[j]-F[i]==move,axis=1)
        u,b=i[take],j[take]
        C=v[u]@v[b]
        observed=(np.vdot(excited[b],ground[u])-np.vdot(excited[u],ground[b]))/(2j)
        pred=-C*np.sin(theta)*np.cos(theta)*np.vdot(h,(z[:,r]-z[:,r+1])*g)
        electric=np.vdot(excited,F[:,8*r,None]*ground)
        assert abs(observed-pred)<1e-11 and abs(electric)<1e-11
        direct.append([theta,r,C,abs(observed),abs(pred),abs(electric),err])
save('ribbon','theta,r,C,matrixElement,prediction,electric,residual',direct)
# A different comparison. Supply 3 collective label bits transforming
# as axial components. Conditional weights preserve the observed flux law.
F,edges=basis(2,0,0)
n=(F**2).sum(1)
H,v=parent(n,edges,2)
corners=np.array([[x,y,z] for x in [-1,1] for y,z in [(-1,-1),(-1,1),(1,1),(1,-1)]])
links=[(j,(j+1)%4) for j in range(4)]+[(j,j+4) for j in range(4)]+[(j+4,4+(j+1)%4) for j in range(4)]
mag=F@np.array([np.cross(corners[a],corners[b])/8 for a,b in links])
bits=np.array(list(product([-1,1],repeat=3)))
N=len(F)*8
i,j=edges
a=(8*i[:,None]+np.arange(8)).ravel()
b=(8*j[:,None]+np.arange(8)).ravel()
data=[]
for eta in [0,.25,.5,1]:
    p=np.exp(eta*mag@bits.T)
    p/=p.sum(1,keepdims=True)
    pi=p*v[:,None]**2
    assert np.max(abs(pi.sum(1)-v*v))<1e-14
    rho=pi.ravel()
    for rate in [.25,1]:
        G=np.zeros((N,N))
        G[a,b]=G[b,a]=1
        for h in [1,2,4]:G[np.arange(N),np.arange(N)^h]=rate
        G*=np.minimum(1,rho[None,:]/rho[:,None])
        G-=np.diag(G.sum(1))
        psi=np.sqrt(rho)
        A=-G*psi[:,None]/psi[None,:]
        assert np.max(abs(A-A.T))<1e-12 and np.linalg.norm(A@psi)<1e-12
        w,Y=np.linalg.eigh(A)
        X=np.array([np.repeat(mag[:,0],8),np.tile(bits[:,0],len(F))]).T
        W=Y.T@(X*psi[:,None])
        assert np.linalg.norm(W[0])<1e-11
        C=W.T@W
        first=w[(W**2).sum(1)>1e-11].min()
        residue=W[abs(w-first)<1e-8]**2
        for t in [0,1,2,4]:
            B=W.T@(np.exp(-t*w)[:,None]*W)
            if eta==0:
                assert abs(B[0,1])<1e-12
                assert abs(B[1,1]-np.exp(-2*rate*t))<1e-12
            data.append([eta,rate,t,first,*list(residue.sum(0)/C.diagonal()),
                         B[0,0],B[1,1],B[0,1],B[0,1]/np.sqrt(C[0,0]*C[1,1])])
save('labels','eta,flip,t,first,magFraction,bitFraction,mag,bit,cross,scaledCross',data)
print('labels',np.round(np.array(data)[::4,:6],5))
# Mixed positive quadratic frequency matrices at fixed k. A source
# couples to the first coordinate in each independently supplied model.
rows=[]
for theta in [0,np.pi/6,np.pi/4,np.pi/3,np.pi/2]:
    r=np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
    for k in [.5,.25,.125,.0625]:
        for c in [.5,1,2]:
            M=r@np.diag([(c*k)**2,1+k*k])@r.T
            w,U=np.linalg.eigh(M)
            assert abs(np.sqrt(w[0])/k-c)<1e-10
            assert abs(U[0,0]**2-np.cos(theta)**2)<1e-10
            rows.append([theta,k,c,*np.sqrt(w),U[0,0]**2,U[1,0]**2])
save('mixing','angle,k,c,light,heavy,sourceFraction,otherFraction',rows)
# If the bare visible diagonal is held at D^2 k^4, positivity
# restricts the off-diagonal and the visible residue of a linear mode.
tests=[]
for k in [.5,.25,.125,.0625,.03125]:
    for r in [0,.5,.9,1.1]:
        M=np.array([[.35**2*k**4,r*.35*k**3],[r*.35*k**3,k*k]])
        w,U=np.linalg.eigh(M)
        assert (w[0]<0)==(r>1)
        if r<=1:assert U[0,1]**2<=.35**2*k*k+1e-12
        tests.append([k,r,*w,U[0,1]**2,.35**2*k*k])
save('stability','k,r,lowSquared,highSquared,highVisible,boundIfStable',tests)
