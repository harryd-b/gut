"""Spatial response of held pairs, with full-space residual checks."""
from phase279solve import basis,parts,operator
from phase280solve import root as previous
from scipy.sparse import kron,eye,diags,csr_matrix
from scipy.sparse.linalg import eigsh
import numpy as np
from concurrent.futures import ProcessPoolExecutor,as_completed
import csv,sys
root=previous.parent/'phase281'
def read(name):
    with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)
cases=[tuple(int(t[k]) for k in ['L','W','d','x','y']) for t in read('geometry') if t['scope']=='planned']
def arms(L,W,d,x,y):
    return [((x+a)*W+y,(x+b)*W+y) for a,b in [(0,d),(1,d+1),(0,d+1),(1,d)]]
def flip(L,W,i,j):
    return (L-1-j//W)*W+j%W,(L-1-i//W)*W+i%W
def key(L,W,i,j):return (L,W,*min((i,j),flip(L,W,i,j)))
jobs=sorted({key(L,W,i,j) for L,W,d,x,y in cases for i,j in arms(L,W,d,x,y)})
grid=np.unique(np.r_[np.arange(65)/64,469/1024,470/1024])
def build(L,W,i,j,s):
    F,q,D,P=basis(L,W,i,j)
    diag,V,T=parts(F,q,D,P)
    neutral=(abs(D)@abs(q)==0)
    esc=(1+F**2)/4.
    esc[:,~neutral]=(1+F[:,~neutral]*(D@q)[~neutral])/2
    assert np.array_equal(esc.sum(1),V)
    m=2**len(T) if s else 1
    a=np.arange(m)
    H=operator(diag,T,0).tocsr()
    if s:
        t=sum(T)
        H=kron(diags(diag)+(t+t.T)/np.sqrt(2),eye(m),format='csr')
        H+=diags(np.tile([2.*z.bit_count() for z in range(m)],len(F)))
        for h,t in enumerate(T):
            R=csr_matrix((1.-2*((a>>h)&1),(a^(1<<h),a)),shape=(m,m))
            H+=kron((t-t.T)/np.sqrt(2),R,format='csr')
        v=np.random.default_rng(281).normal(size=len(F)*m)
        assert np.max(abs(H@v-operator(diag,T,1)@v))<1e-10
    return F,D,T,H,m,esc,neutral

def local(F,T,U,s):
    cost=(F**2).sum(1)
    face=[];spin=[]
    for h,t in enumerate(T):
        b,a=t.nonzero()
        delta=cost[b]-cost[a]
        X,Y=U[a],U[b]
        diag=np.sum((X**2).sum(1)*np.exp2(-np.maximum(0,delta))+(Y**2).sum(1)*np.exp2(-np.maximum(0,-delta)))
        if s:
            Z=X.reshape(len(X),-1,2,2**h)
            X=(X+np.stack([-Z[:,:,1],Z[:,:,0]],axis=2).reshape(X.shape))/np.sqrt(2)
        face.append(diag-2*np.sum((Y*X).sum(1)*np.exp2(-abs(delta)/2)))
        spin.append(2*np.sum(U[:,((np.arange(U.shape[1])>>h)&1)==1]**2))
    return np.array(face),np.array(spin)

def solve(job):
    L,W,i,j,s=job
    F,D,T,H,m,esc,neutral=build(*job)
    d=H.diagonal()
    v=np.repeat(esc.sum(1),m)
    rng=np.random.default_rng(281)
    def model(reverse):
        Q=np.empty((len(v),0));gaps=[]
        for it in range(24):
            x=([1.,0.,.5] if reverse else [0.,1.,.5])[it] if it<3 else grid[res.argmax()]
            H.setdiag(d+x*v)
            k=2 if it<3 and not reverse else 1
            e,u=eigsh(H,k=k,which='SA',v0=rng.normal(size=len(v)),tol=1e-13,ncv=18)
            if k==2:gaps.append(min(e[1]-e[0],2 if not s else np.inf))
            u=u[:,0].copy()
            for _ in range(2):u-=Q@(Q.T@u)
            assert np.linalg.norm(u)>1e-14
            Q=np.column_stack([Q,u/np.linalg.norm(u)])
            if it<2:continue
            H.setdiag(d)
            Y=H@Q;Z=v[:,None]*Q
            G=Q.T@Y;B=Q.T@Z
            E,C=np.linalg.eigh(G+grid[:,None,None]*B)
            E,C=E[:,0],C[:,:,0]
            R=np.linalg.qr(np.column_stack([Y-Q@G,Z-Q@B]),mode='r')
            res=np.linalg.norm(np.column_stack([C,C*grid[:,None]])@R.T,axis=1)
            if res.max()<3e-9:break
        assert res.max()<3e-9
        return E,res,Q,C,gaps
    E,r,Q,C,gaps=model(False)
    e,t,A,B,_=model(True)
    restart=abs(E-e)
    ov=np.abs((C[1:]*C[:-1]).sum(1))
    assert min(gaps)>1e-5 and ov.min()>.95 and restart.max()<1e-8
    assert np.min(abs(((C@(Q.T@A))*B).sum(1)))>1-1e-7
    del A,B
    # Sum over the orientation states before contracting the grid.
    Z=Q.reshape(len(F),m,-1)
    prob=np.einsum('ti,fij,tj->tf',C,Z.transpose(0,2,1)@Z,C,optimize=True)
    mean=prob@F;second=prob@(F**2);escape=prob@esc
    assert np.max(abs(mean@D-(F[0]@D)))<1e-8
    fac=[];spin=[]
    for h in [0,-1]:
        a,b=local(F,T,(Q@C[h]).reshape(len(F),m),s)
        assert abs(sum(a)+sum(b)+grid[h]*escape[h].sum()-E[h])<1e-7
        fac.append(a);spin.append(b)
    return dict(job=job,E=E,res=np.maximum(r,t),restart=restart,gaps=gaps,ov=ov,mean=mean,second=second,
                escape=escape,neutral=neutral,face=fac,spin=spin,states=len(v))
def name(job):return '_'.join(map(str,job))
if __name__=='__main__':
    folder=root/'arms'
    folder.mkdir(exist_ok=True)
    tasks=[(*job,s) for s in [0,1] for job in jobs]
    print('tasks',len(tasks),flush=True)
    with ProcessPoolExecutor(max_workers=5) as pool:
        futures=[pool.submit(solve,j) for j in tasks if '--resume' not in sys.argv or not (folder/(name(j)+'.npz')).exists()]
        for future in as_completed(futures):
            data=future.result()
            np.savez_compressed(folder/name(data['job']),grid=grid,**data)
            print(data['job'],max(data['res']),flush=True)
