"""Strip fixed-divergence basis from upper leg flux. No full-space enumeration."""
from phase278base import *
from scipy.sparse import coo_matrix,diags
from functools import lru_cache
ref=read('energies')
records=[];checks=[]

@lru_cache(None)
def energy(L,i,j):
    # x is the top-leg outgoing flux, bottom fixed by cut, rungs by Gauss.
    edges,faces=strip(L)
    I=np.eye(2*L,dtype=int)
    q=I[i]-I[j]
    keys=3**np.arange(L-1)
    x=(np.arange(3**(L-1))[:,None]//keys)%3-1
    y=np.cumsum(q.reshape(L,2).sum(1))[:-1]-x
    z=q[::2]+np.pad(x,((0,0),(1,0)))-np.pad(x,((0,0),(0,1)))
    F=np.column_stack([z,np.stack([x,y],axis=2).reshape(len(x),-1)])
    valid=np.max(abs(F),axis=1)<=1
    ids=np.flatnonzero(valid)
    F=F[valid];x=x[valid]
    D=np.array([I[a]-I[b] for a,b in edges])
    assert np.all(F@D==q)
    cost=(F**2).sum(1)
    face=np.zeros(len(F))
    moves=[]
    for h,key in enumerate(keys):
        a=np.flatnonzero((x[:,h]<1)&(np.max(abs(F+faces[h]),axis=1)<=1))
        b=np.searchsorted(ids,ids[a]+key)
        assert np.all(F[b]==F[a]+faces[h])
        delta=cost[b]-cost[a]
        face[a]+=np.exp2(-np.maximum(0,delta))
        face[b]+=np.exp2(-np.maximum(0,-delta))
        moves.append(coo_matrix((-np.exp2(-abs(delta)/2),(b,a)),shape=(len(F),)*2).tocsr())
    T=sum(moves)
    H=T+T.T+diags(face)
    escape=np.zeros(len(F))
    for h,d in enumerate(D):
        for sign in [-1,1]:
            Q=q+sign*d
            if max(abs(Q))>1:continue
            delta=1+2*sign*F[:,h]+Q@Q-q@q
            escape+=(abs(F[:,h]+sign)<=1)*np.exp2(-np.maximum(0,delta))
    out=[]
    for pin in [0,1]:
        M=joint(H+diags((1-pin)*escape),moves,np.pi/4,1)
        w,V=eigsh(M,k=1,which='SA',tol=2e-10,v0=np.random.default_rng(278).normal(size=M.shape[0]))
        err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
        assert err<1e-8
        if L<=5:
            r=ref[(ref['L']==L)&(ref['step']==1)&(ref['g']==1)&(ref['pin']==pin)&(ref['i']==min(i,j))&(ref['j']==max(i,j))][0]
            assert abs(w[0]-r['E'])<1e-9 and len(V)==r['states']
        checks.append([L,i,j,pin,len(V),w[0],err])
        out.append(w[0])
        del M,V
    return np.array(out)
def E(L,i,j):
    # Reflection at either axis and simultaneous sign reversal.
    return energy(L,*min(tuple(sorted([a^b,c^b])) for a,c in [(i,j),(2*L-1-i,2*L-1-j)] for b in [0,1]))
for L in range(4,9):
    a=2*((L-2)//2)
    for kind,(i,k,j,l) in enumerate([(a,a+3,a+1,a+2),(0,2,2*L-4,2*L-2),
                                      (0,2*L-2,2*L-4,2)]):
        contrast=E(L,i,j)+E(L,k,l)-E(L,i,l)-E(L,k,j)
        d=L-2
        for pin,val in enumerate(contrast):
            factor=[0,2/(d*(d*d-1)),2*(1-1/d)][kind]
            records.append([L,kind,pin,i,k,j,l,val,val/factor if factor else np.nan])
        print(L,kind,contrast,flush=True)
        save('length','L,kind,pin,i,k,j,l,contrast,impliedA',records)
        save('reduced','L,i,j,pin,states,E,residual',checks)

# Keep the eight-rung system fixed while varying separation. Two long
# pairs of length d versus two one-edge pairs on the same leg.
fixed=[]
for d in range(2,7):
    v=E(8,0,2*d)+E(8,2,2*d+2)-E(8,0,2)-E(8,2*d,2*d+2)
    for pin,val in enumerate(v):
        fixed.append([d,pin,val,val/(2*(1-1/d)),val/(2*(d-1))])
    print('fixed',d,v,flush=True)
save('fixed','d,pin,contrast,impliedA,impliedTension',fixed)
save('reduced','L,i,j,pin,states,E,residual',checks)
