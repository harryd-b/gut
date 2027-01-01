"""Open 2 x 2 x L bounded electric Hamiltonian. No exterior links."""
from itertools import product
from pathlib import Path
import csv
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh


out=Path(__file__).resolve().parents[1]/'data'/'phase258'
out.mkdir(parents=True,exist_ok=True)
zs=[0.,.05,.25,1.,4.]


def basis(L,start,end):
    q=np.zeros((L,4),int)
    q[start,0]+=1
    q[end,0]-=1
    h=np.array(list(product((-1,0,1),repeat=4)),np.int8)
    div=h-np.roll(h,1,axis=1)
    layers={tuple([0]*4):np.zeros((1,0),np.int8)}
    for i in range(L):
        nxt={}
        for key,prev in layers.items():
            for square,exit_flux in zip(h,q[i]+key-div):
                if max(abs(exit_flux))>(0 if i==L-1 else 1): continue
                block=np.r_[square,exit_flux] if i<L-1 else square
                vals=np.column_stack((prev,np.broadcast_to(block,(len(prev),len(block))))).astype(np.int8)
                nxt.setdefault(tuple(exit_flux),[]).append(vals)
        layers={k:np.vstack(v) for k,v in nxt.items()}
    F=layers[(0,0,0,0)]
    D=np.zeros((4*L,F.shape[1]),np.int8)
    loops=[]
    for i in range(L):
        loop=np.zeros(F.shape[1],np.int8)
        loop[8*i:8*i+4]=1
        loops.append(loop)
        for j in range(4):
            k=(j+1)%4
            D[i*4+j,8*i+j]=1
            D[i*4+k,8*i+j]=-1
            if i==L-1:continue
            D[i*4+j,8*i+4+j]=1
            D[i*4+4+j,8*i+4+j]=-1
            l=np.zeros_like(loop)
            l[[8*i+j,8*i+4+k]]=1
            l[[8*i+8+j,8*i+4+j]]=-1
            loops.append(l)
    assert (F@D.T==q.ravel()).all() and not (np.array(loops)@D.T).any()
    # For 28 links use base 3 and explicitly reject overflow.
    weights=3**np.arange(F.shape[1],dtype=np.int64)
    key=F@weights
    order=key.argsort()
    pairs=[]
    for step in loops:
        I=np.flatnonzero(np.all(F[:,step!=0]*step[step!=0]!=1,axis=1))
        target=key[I]+step@weights
        J=order[np.searchsorted(key[order],target)]
        assert np.all(F[J]-F[I]==step)
        pairs.append(np.stack([I,J]))
    return F,np.concatenate(pairs,axis=1)


def parent(n,pairs,a):
    i,j=pairs
    logw=np.log(a/(8-2*a))*n
    psi=np.exp((logw-logw.max())/2)
    psi/=np.linalg.norm(psi)
    diff=logw[j]-logw[i]
    r=np.exp(np.minimum(0,diff))
    t=np.exp(np.minimum(0,-diff))
    A=coo_matrix((-np.sqrt(r*t),(i,j)),shape=(len(n),len(n))).tocsr()
    H=A+A.T+diags(np.bincount(i,r,len(n))+np.bincount(j,t,len(n)))
    assert np.linalg.norm(H@psi)<1e-10
    return H,psi


def run():
    with (out/'prism.csv').open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('L start end d a z dimension energy relative derivative slope0 residual transverse_S moment'.split())
        for L in (2,3,4):
            vac={}
            for start,end in [(0,j) for j in range(L)]+([(1,2)] if L==4 else []):
                F,pairs=basis(L,start,end)
                n=np.abs(F).sum(1)
                assert n.min()==end-start
                # Real transverse flux along a fixed side, sign-reversed on
                # the opposite side. First nonconstant open cosine profile.
                k=np.pi/L
                O=(F[:,0::8]-F[:,2::8])@np.cos(k*(np.arange(L)+.5))/np.sqrt(L)
                for a in (1,2):
                    H,psi=parent(n,pairs,a)
                    slope=(psi**2)@n/2
                    for z in zs:
                        M=H+diags(z*n/2)
                        if z==0: E=0.
                        else:
                            e,U=eigsh(M,k=1,which='SA',tol=2e-11,v0=psi)
                            E=e[0];psi=U[:,0]
                        defect=np.linalg.norm(M@psi-E*psi)
                        assert defect<1e-8 and E+1e-9>=z*(end-start)/2
                        if start==end:vac[a,z]=E
                        vec=psi*(O-(psi**2)@O)
                        S=vec@vec
                        mean=vec@(M@vec)/S-E
                        wr.writerow([L,start,end,end-start,a,z,len(n),E,E-vac[a,z],(psi**2)@n/2,slope,defect,S,mean])
                f.flush()
                print(L,start,end,len(n),flush=True)


if __name__=='__main__':
    run()
