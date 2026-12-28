"""Gauss-reduced signed link basis. Positive moves index columns to rows."""
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags
root=Path(__file__).resolve().parents[1]/'data'/'phase270'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
def cycle(L):
    return [(i,(i+1)%L) for i in range(L)]
links=cycle(4)+[(i,i+4) for i in range(4)]+[(i+4,j+4) for i,j in cycle(4)]
P=np.zeros((6,12),dtype='b')
P[0,:4]=1;P[5,8:]=1
for j in range(4):
    P[1+j,[j,4+(j+1)%4,j+8,4+j]]=[1,1,-1,-1]
# Consistent orientation in the same Cartesian plane.
P[[3,4]]*=-1
class Space:
    def __init__(self,links,loops,source=0,y=.5):
        L=len(links)
        V=1+max(max(e) for e in links)
        D=np.array([np.eye(V,dtype='b')[i]-np.eye(V,dtype='b')[j] for i,j in links]).T
        assert not (D@loops.T).any()
        keys=3**np.arange(L)
        F=(np.arange(3**L)[:,None]//keys%3-1).astype('b')
        Q=F@D.T-source
        keep=np.max(abs(Q),axis=1)<=int(y>0)
        self.F=F=F[keep];self.Q=Q=Q[keep]
        self.n=(F**2).sum(1);self.N=(Q**2).sum(1)
        w=np.exp2(-self.n.astype(float))*y**self.N
        self.v=np.sqrt(w/w.sum())
        self.keys=keys;self.codes=codes=(F+1)@keys
        idx=np.full(3**L,-1);idx[codes]=np.arange(len(F))
        self.idx=idx
        edge=[]
        self.p=len(loops)
        for h,g in enumerate(np.vstack([loops,np.eye(L,dtype='b')])):
            a=np.flatnonzero(abs(F+g).max(1)<=1)
            b=idx[codes[a]+g@keys]
            ok=b>=0
            assert np.all(F[b[ok]]-F[a[ok]]==g)
            assert np.all(Q[b[ok]]-Q[a[ok]]==D@g)
            edge.append(np.stack([a[ok],b[ok],np.full(ok.sum(),h)]))
        self.i,self.j,self.h=np.concatenate(edge,axis=1)
        self.ratio=w[self.j]/w[self.i]
    def matrix(self,rate,phase=0):
        i,j=self.i,self.j
        prop=np.where(self.h<self.p,1.,rate)
        r=prop*np.minimum(1,self.ratio);s=prop*np.minimum(1,1/self.ratio)
        d=np.bincount(i,r,len(self.v))+np.bincount(j,s,len(self.v))
        a=-np.sqrt(r*s)
        if np.any(phase):a=a*np.exp(1j*phase)
        B=coo_matrix((a,(j,i)),shape=(len(d),len(d))).tocsr()
        H=B+B.getH()+diags(d)
        assert np.linalg.norm((H-H.getH()).data)<1e-12
        if not np.any(phase):assert np.linalg.norm(H@self.v)<1e-11
        return H
