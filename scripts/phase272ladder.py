"""Symmetry reduction in the rephased X basis before joint matrix assembly."""
from phase272base import read,save,previous
from phase271base import Space,parts,projected
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.sparse.linalg import eigsh

def ladder_blocks(L,theta=np.pi/4):
    links=[]
    P=np.zeros((L,3*L),dtype='b')
    for j in range(L):
        a=2*j;b=(a+2)%(2*L)
        links.extend([(a,b),(a+1,b+1),(a,a+1)])
        P[j,3*j:3*j+3]=[1,-1,-1]
        P[j,3*((j+1)%L)+2]=1
    A=Space(links,P)
    n=len(A.v)
    H,T=parts(A)
    D=projected(H,T,theta)
    S=[(t-t.T)*np.sin(theta) for t in T]
    spins=range(1<<L)
    swap=A.F.reshape(-1,L,3)[:,:,[1,0,2]].copy()
    swap[:,:,2]*=-1
    def index(F):
        j=A.idx[(F+1)@A.keys]
        assert min(j)>=0
        return j.astype(np.int32)
    leg=index(swap.reshape(-1,3*L))
    charge=index(-A.F)
    shift=index(np.roll(A.F,3,axis=1))
    ids=np.arange(n,dtype=np.int32)
    # Both involutions reverse plaquette signs. The vacuum is even under
    # both and the two probes are odd under both.
    def matrices(m,parity,g,leg_parity=None):
        # parity denotes charge conjugation. The older probes have equal
        # leg and charge parities. A symmetric longitudinal wave does not.
        lp=parity if leg_parity is None else leg_parity
        q=2*np.pi*m/L
        dtype=complex if m else float
        rep=np.full((len(spins),n),n*len(spins),dtype=np.int32)
        amp=np.zeros(rep.shape,dtype=dtype)
        a=ids
        for j in range(L):
            phase=np.exp(-1j*q*j) if m else 1.
            for b,flip,character in [(a,0,1),(leg[a],1,lp),(charge[a],1,parity),(leg[charge[a]],0,lp*parity)]:
                for s in spins:
                    t=((s<<j)|(s>>(L-j)))%len(spins)
                    code=t*n+b
                    v=phase*character*((-1)**s.bit_count() if flip else 1)
                    u=rep[s]
                    less=code<u
                    amp[s,less]=0
                    np.minimum(u,code,out=u)
                    amp[s,code==u]+=v
            a=shift[a]
        assert np.array_equal(a,ids)
        valid=abs(amp)>1e-6
        keep=valid&(rep==ids+np.arange(len(spins))[:,None]*n)
        dim=keep.sum()
        norm=np.sqrt(np.bincount(rep[valid],abs(amp[valid])**2,minlength=rep.size))
        col=np.cumsum(keep.ravel(),dtype=np.int32)-1
        B=[]
        for s in spins:
            ok=valid[s]
            r=rep[s,ok]
            B.append(csr_matrix((amp[s,ok]/norm[r],col[r],np.r_[0,np.cumsum(ok,dtype=np.int32)]),shape=(n,dim)))
        del norm,col,rep,amp
        rows=[]
        for s in spins:
            k=keep[s]
            if not k.any():continue
            Y=D[k]@B[s]+(2*g*s.bit_count())*B[s][k]
            for j,R in enumerate(S):
                Y+= (1 if s&(1<<j) else -1)*(R[k]@B[s^(1<<j)])
            rows.append(Y.multiply((1/B[s][k].data)[:,None]).tocsr())
        K=vstack(rows,format='csr')
        del rows
        assert np.linalg.norm((K-K.getH()).data)<1e-7
        return K,B
    return A,matrices

def ladder(L,momenta=(0,1)):
    A,matrices=ladder_blocks(L)
    n=len(A.v)
    spins=range(1<<L)
    def block(m,parity,g):
        K,B=matrices(m,parity,g)
        dim=K.shape[0]
        w,V=eigsh(K,k=1,which='SA',tol=2e-10,ncv=18,v0=np.random.default_rng(272).normal(size=dim))
        err=np.linalg.norm(K@V[:,0]-w[0]*V[:,0])
        assert err<1e-8
        psi=np.array([b@V[:,0] for b in B])
        assert abs(np.linalg.norm(psi)-1)<1e-10
        return w[0],psi,dim,err
    for g in ([1,.25,4] if L==3 else [1]):
        E,v,_,err=block(0,1,g)
        print('vacuum',L,g,E,flush=True)
        for m in momenta:
            w,u,dim,res=block(m,-1,g)
            phase=np.exp(2j*np.pi*m*np.arange(L)/L)/np.sqrt(L)
            row=[L,g,m,n*len(spins),dim,E,w-E,max(err,res)]
            flux=v*(A.F[:,2::3]@phase)
            orient=np.zeros_like(flux)
            for s in spins:
                for j in range(L):
                    orient[s]+=phase[j]*(1-2*((s>>j)&1))*v[s^(1<<j)]
            for X in (flux,orient):
                row.append(abs(np.vdot(u,X))**2/np.vdot(X,X).real)
            if L<5 and g==1:
                ref=read('odd',previous)
                b=ref[(ref['L']==L)&(ref['m']==m)][0]
                np.testing.assert_allclose([row[6],*row[-2:]],[b['gap'],b['fluxFraction'],b['orientationFraction']],atol=1e-7)
            print(row,flush=True)
            yield row

header='L,g,m,states,block,E,gap,residual,flux,orientation'
if __name__=='__main__':
    rows=[]
    for L in [3,4,5]:
        rows.extend(ladder(L))
        save('modes',header,rows)
