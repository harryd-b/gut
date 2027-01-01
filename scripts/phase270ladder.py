"""Translation reduction before constructing sparse Hamiltonians on two legs."""
from phase270base import save
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
rows=[];response=[]
def propagate(H,E,X):
    a=[];b=[];prev=np.zeros_like(X);u=X/np.linalg.norm(X)
    for i in range(60):
        y=H@u-E*u
        if i:y-=b[-1]*prev
        a.append(np.vdot(u,y).real)
        y-=a[-1]*u
        b.append(np.linalg.norm(y))
        if b[-1]<1e-12:break
        prev,u=u,y/b[-1]
    def values(n):
        J=np.diag(a[:n])+np.diag(b[:n-1],1)+np.diag(b[:n-1],-1)
        w,R=np.linalg.eigh(J)
        return np.exp(-np.outer([1,2,4,1j,2j],w))@(R[0]**2)
    val=values(len(a))
    diff=np.max(abs(val-values(min(len(a),36))))
    assert diff<1e-7
    return [*val[:3].real,*val[3:].real,*val[3:].imag,np.log(val[1].real/val[2].real)/2,diff]
for L,dimension,caps in [(3,2865,0),(4,37591,0),(4,37591,1),(5,508797,0)]:
    # Each cell stores the two forward links then the rung, oriented down.
    key=3**np.arange(3*L)
    def info(F):
        q=F[:,:,:2]-np.roll(F[:,:,:2],1,axis=1)
        q[:,:,0]+=F[:,:,2];q[:,:,1]-=F[:,:,2]
        return abs(q).max((1,2))<=1,(F**2).sum((1,2))+(q**2).sum((1,2))
    def orbit(code):
        r=code.copy();a=code.copy();j=np.zeros_like(code)
        for t in range(1,L):
            a=a//27+(a%27)*(27**(L-1))
            j[a<r]=t;r=np.minimum(r,a)
        return r,j
    # T is a right roll, so the left-roll count j gives F=T^j rep.
    keep=[]
    for start in range(0,27**L,100000):
        z=np.arange(start,min(start+100000,27**L))
        z=z[orbit(z)[0]==z]
        F=((z[:,None]//key)%3-1).astype('b').reshape(-1,L,3)
        keep.append(z[info(F)[0]])
    codes=np.concatenate(keep)
    F=((codes[:,None]//key)%3-1).astype('b').reshape(-1,L,3)
    p=np.full(len(F),L)
    for t in range(1,L):
        mask=(F==np.roll(F,t,axis=1)).all((1,2))
        p[mask]=np.minimum(p[mask],t)
    assert sum(p)==dimension
    cost=info(F)[1]
    diag=np.zeros(len(F))
    moves=list(np.eye(3*L,dtype='b').reshape(3*L,L,3))
    for j in range(L):
        g=np.zeros((L,3),dtype='b')
        g[j]=[1,-1,-1];g[(j+1)%L,2]=1
        moves.append(g)
    if caps:
        for side in [0,1]:
            g=np.zeros((L,3),dtype='b')
            g[:,side]=1
            moves.append(g)
    edges=[]
    for h,g in enumerate(moves):
        for s in [-1,1]:
            G=F+s*g
            good,u=info(G)
            x=np.flatnonzero(good&(abs(G).max((1,2))<=1))
            delta=u[x]-cost[x]
            new=codes[x]+s*(g.ravel()@key)
            c,j=orbit(new)
            y=np.searchsorted(codes,c)
            assert np.array_equal(codes[y],c) and np.array_equal(cost[y],u[x])
            diag[x]+=np.exp2(-np.maximum(delta,0).astype(float))
            v=-np.exp2(-abs(delta)/2)*np.sqrt(p[x]/p[y])
            edges.append((x,y,v,j,np.full(len(x),s if h>=3*L else 0)))
    x,y,v,j,b=(np.concatenate(a) for a in zip(*edges))
    for step in ([0] if caps else [0,1,2]):
        for m in [0,1,-1]+([2] if L==4 else [2,-2] if L==5 else []):
            q=2*np.pi*m/L
            use=p*m%L==0
            idx=np.cumsum(use)-1
            ok=use[x]&use[y]
            Z=v[ok]*np.exp(1j*(b[ok]*(step*np.pi/4)-q*j[ok]))
            H=coo_matrix((Z,(idx[y[ok]],idx[x[ok]])),shape=(sum(use),)*2).tocsr()
            H.setdiag(H.diagonal()+diag[use])
            assert np.linalg.norm((H-H.getH()).data)<1e-8
            if m==0 and step==0:H=H.real
            if m==0 and step==0:assert np.linalg.norm(H@(np.sqrt(p)*np.exp2(-cost/2)))<1e-9
            count=3 if m==0 else 2
            start=np.random.default_rng(270).normal(size=H.shape[0])
            w,R=eigsh(H,k=count,v0=start,tol=1e-10,which='SA')
            order=np.argsort(w);w=w[order];R=R[:,order]
            if m==0:
                E=w[0];psi=R[:,0]
            assert w[0]>=E-1e-8
            X=psi*(F[:,:,2]@np.exp(1j*q*np.arange(L)))/np.sqrt(L)
            if m==0:X-=psi*np.vdot(psi,X)
            X=X[use]
            S=np.vdot(X,X).real
            if not caps and abs(m)<=1:
                response.append([L,step,m,*propagate(H,E,X)])
            gap=w[int(m==0)]-E
            power=abs(R[:,abs(w-E-gap)<1e-7].conj().T@X)**2
            rows.append([L,step,m,dimension,H.shape[0],E,gap,S,power.sum()/S,
                         np.vdot(X,H@X).real/S-E,np.linalg.norm(H@R-R*w),caps])
        print(L,step,E,flush=True)
assert abs(min(r[6] for r in rows if r[-1])-1.299628913688)<1e-8
save('ladder','L,step,m,states,block,E,gap,power,fraction,mean,residual,caps',rows)
save('rung','L,step,m,t1,t2,t4,re1,re2,im1,im2,E24,error',response)
