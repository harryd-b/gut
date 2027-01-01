"""Phase 280. Exact joint sparse sweep. Set OPENBLAS_NUM_THREADS=1."""
from phase279solve import basis,parts,operator,images,probes,root as old
import csv,json,sys
import numpy as np
from scipy.sparse import kron,eye,diags,csr_matrix
from scipy.sparse.linalg import eigsh
from concurrent.futures import ProcessPoolExecutor,as_completed
root=old.parent/'phase280'
root.mkdir(exist_ok=True)
def write(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def canon(i,j):return min(images(5,3,i,j))[:2]
def pairs(p):
    i,k,j,l=p
    return [canon(a,b) for a,b in [(i,j),(k,l),(i,l),(k,j)]]
tests=[t for t in probes(5,3) if t[0]!='square' and t[2]<2]
jobs=sorted({pair for *_,p in tests for pair in pairs(p)})
primary={pair for n,x,y,p in tests if n=='K3' for pair in pairs(p)}
def build(i,j,s,L=5):
    F,q,D,P=basis(L,3,i,j)
    diag,V,T=parts(F,q,D,P)
    B=(len(D)+(F**2).sum(1))/4
    near=np.zeros(len(F))
    mask=(abs(D)@abs(q))>0
    for k in np.flatnonzero(mask):
        d=D[k]
        for a in [-1,1]:
            Q=q+a*d
            if max(abs(Q))<=1:
                delta=(F[:,k]+a)**2-F[:,k]**2+Q@Q-q@q
                near+=(abs(F[:,k]+a)<=1)*np.exp2(-np.maximum(0,delta))
    far=((~mask).sum()+(F[:,~mask]**2).sum(1))/4
    assert np.array_equal(near+far,V)
    common=np.flatnonzero(abs(D)@abs(q)==2)
    const=1+mask.sum()/2
    if len(common):
        k=common[0]
        const=const+.5-(F[:,k]*(D[k]@q//2)==1)
    assert np.all(near==const)
    m=2**len(T) if s else 1
    H=operator(diag,T,0)
    if s:
        t=sum(T)
        a=np.arange(m)
        H=kron(diags(diag)+(t+t.T)/np.sqrt(2),eye(m),format='csr')
        H+=diags(np.tile([2.*z.bit_count() for z in range(m)],len(F)))
        for h,t in enumerate(T):
            R=csr_matrix((1.-2*((a>>h)&1),(a^(1<<h),a)),shape=(m,m))
            H+=kron((t-t.T)/np.sqrt(2),R,format='csr')
        v=np.random.default_rng(280).normal(size=len(F)*m)
        assert np.max(abs(H@v-operator(diag,T,1)@v))<1e-10
    return F,H.tocsr(),m,dict(B=B,P=V-B,far=far,near=near,V=V)

def sweep(job):
    i,j,s,mode,grid=job
    F,H,m,A=build(i,j,s)
    rng=np.random.default_rng(280)
    n=H.shape[0]
    base=H.diagonal()
    def solve(label,extra,v,k,tol):
        H.setdiag(base+np.repeat(extra,m))
        e,u=eigsh(H,k=k,which='SA',v0=v,tol=tol,ncv=18)
        r=np.linalg.norm(H@u[:,0]-e[0]*u[:,0])
        assert r<1e-8,(label,r)
        return e,u[:,0].copy(),r
    specs=[(str(x),x*A['V']) for x in grid]
    if mode=='main':
        specs.extend((t,A[t]) for t in ('B','P','far','near'))
    rows=[]
    vectors=[]
    for h,(label,extra) in enumerate(specs):
        v=rng.normal(size=n)
        e,u,r=solve(label,extra,v,2,1e-11)
        gap=min(e[1]-e[0],2 if not s else np.inf)
        assert gap>1e-5
        ov=abs(u@vectors[-1]) if h and h<len(grid) else 1.
        prob=(u.reshape(len(F),m)**2).sum(1)
        f=prob@F
        sec=prob@(F**2)
        if j-i==9:assert abs(f[3:6].sum()-1)<1e-8
        row=dict(i=i,j=j,step=s,label=label,E=e[0],gap=gap,res=r,overlap=ov,
                 **{k:prob@a for k,a in A.items()},flux=f[3:6].tolist(),second=sec[3:6].tolist())
        if mode=='main' and label in ('0.0','1.0'):
            with (old/'energies.csv').open() as f0:
                t=next(t for t in csv.DictReader(f0) if tuple(int(t[k]) for k in ('L','W','i','j','step','pin'))==(5,3,i,j,s,1-int(float(label))))
            assert abs(float(t['E'])-e[0])<1e-8
            for key,arr in [('mean',f),('second',sec)]:assert max(abs(arr-json.loads(t[key])))<1e-8
        vectors.append(u)
        rows.append(row)
    for h in range(len(specs)-1,-1,-1):
        label,extra=specs[h]
        start=vectors[h+1] if h+1<len(grid) else rng.normal(size=n)
        e,u,r=solve(label,extra,start,1,1e-12)
        diff=abs(e[0]-rows[h]['E'])
        assert diff<1e-8 and abs(u@vectors[h])>1-1e-7
        rows[h].update(restart=diff,res=max(r,rows[h]['res']))
    return rows

def run(mode,grid,selected):
    rows=[]
    with ProcessPoolExecutor(max_workers=7) as pool:
        tasks=[pool.submit(sweep,(i,j,s,mode,grid)) for s in [0,1] for i,j in sorted(selected)]
        for t in as_completed(tasks):
            a=t.result()
            print(mode,a[0]['i'],a[0]['j'],a[0]['step'],flush=True)
            rows.extend(a)
            write(mode,sorted(rows,key=lambda r:(r['i'],r['j'],r['step'])))
if __name__=='__main__':
    print(jobs,primary,flush=True)
    run('main',list(np.linspace(0,1,9)),jobs)
