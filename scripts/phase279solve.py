"""Column-transfer basis and matrix-free fixed-charge eigensolver."""
from phase279predict import *
from scipy.sparse import csr_matrix,diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh,LinearOperator
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import sys

def basis(L,W,i,j):
    N=L*W
    I=np.eye(N,dtype=int)
    q=I[i]-I[j]
    edges=[(a,a+W) for a in range(N-W)]+[(a,a+1) for a in range(N) if a%W<W-1]
    D=np.array([I[a]-I[b] for a,b in edges])
    loops=[]
    for a in range(N-W):
        if a%W==W-1: continue
        v=np.zeros(len(edges),int)
        for e,t in [((a,a+W),1),((a+1,a+1+W),-1),((a,a+1),-1),((a+W,a+W+1),1)]:
            v[edges.index(e)]=t
        loops.append(v)
    cuts=np.array(list(product([-1,0,1],repeat=W)))
    zero=np.zeros((1,W),int)
    paths=[(zero[0],[],[])]
    for x,col in enumerate(q.reshape(L,W)):
        nxt=[]
        options=cuts if x<L-1 else zero
        for inc,h,v in paths:
            transverse=(inc+col-options).cumsum(axis=1)
            for k in np.flatnonzero((transverse[:,-1]==0)&(abs(transverse).max(1)<=1)):
                nxt.append((options[k],h+list(options[k]),v+list(transverse[k,:-1])))
        paths=nxt
    F=np.array([h[:-W]+v for _,h,v in paths])
    assert np.all(F@D==q) and not (np.array(loops)@D).any()
    return F,q,D,np.array(loops)

def parts(F,q,D,loops):
    n=len(F)
    key=3**np.arange(F.shape[1],dtype=np.int64)
    code=(F+1)@key
    order=code.argsort()
    assert len(np.unique(code))==n
    cost=(F**2).sum(1)
    diag=np.zeros(n)
    moves=[]
    for f in loops:
        a=np.flatnonzero(abs(F+f).max(1)<=1)
        b=order[np.searchsorted(code[order],code[a]+f@key)]
        assert np.all(F[b]==F[a]+f)
        delta=cost[b]-cost[a]
        diag[a]+=np.exp2(-np.maximum(0,delta))
        diag[b]+=np.exp2(-np.maximum(0,-delta))
        moves.append(csr_matrix((-np.exp2(-abs(delta)/2),(b,a)),shape=(n,n)))
    escape=np.zeros(n)
    for k,d in enumerate(D):
        for s in (-1,1):
            Q=q+s*d
            if abs(Q).max()>1:continue
            delta=1+2*s*F[:,k]+Q@Q-q@q
            escape+=(abs(F[:,k]+s)<=1)*np.exp2(-np.maximum(0,delta))
    return diag,escape,moves

def operator(diag,moves,step):
    n=len(diag)
    T=sum(moves)
    angle=step*np.pi/4
    H=diags(diag)+np.cos(angle)*(T+T.T)
    if not step: return H
    spins=2**len(moves)
    shift=2.*np.array([a.bit_count() for a in range(spins)])
    mix=[np.sin(angle)*(t-t.T) for t in moves]
    def apply(u):
        X=u.reshape(n,spins)
        Y=H@X+X*shift
        for h,A in enumerate(mix):
            z=(A@X).reshape(n,-1,2,2**h)
            y=Y.reshape(z.shape)
            y[:,:,1]+=z[:,:,0]
            y[:,:,0]-=z[:,:,1]
        return Y.ravel()
    return LinearOperator((n*spins,)*2,matvec=apply,dtype=float)

def solve(job):
    L,W,i,j=job
    F,q,D,loops=basis(*job)
    diag,escape,moves=parts(F,q,D,loops)
    count=connected_components(sum(moves),directed=False,return_labels=False)
    assert count==1
    rows=[]
    for step,pin in product([0,1],[0,1]):
        M=operator(diag+(1-pin)*escape,moves,step)
        n=M.shape[0]
        rng=np.random.default_rng(279)
        a,b=rng.normal(size=(2,n))
        assert abs(a@(M@b)-b@(M@a))<1e-10*n
        def ground(v,tol):
            if n<=3:
                e,U=np.linalg.eigh(M@np.eye(n))
            else:
                e,U=eigsh(M,k=2,which='SA',v0=v,tol=tol,ncv=min(n,24))
            err=np.linalg.norm(M@U[:,0]-e[0]*U[:,0])
            assert err<1e-8
            return e[0],min(e[1]-e[0],2 if not step else np.inf),U[:,0],err
        e0,g0,u0,r0=ground(a,1e-10)
        e,g,u,r=ground(b,1e-12)
        assert abs(e0-e)<1e-8 and min(g0,g)>1e-7 and abs(u@u0)>1-1e-7
        if not step and pin: assert abs(e)<1e-8
        prob=(u.reshape(len(F),-1)**2).sum(1)
        f=prob@F
        assert np.max(abs(f@D-q))<1e-8
        rows.append(dict(L=L,W=W,i=i,j=j,step=step,pin=pin,states=len(F)*2**len(moves),
            components=count,E=e,gap=g,residual=max(r,r0),restart=abs(e-e0),
            profileError=np.linalg.norm((u0.reshape(len(F),-1)**2).sum(1)@F-f),
            mean=f.tolist(),second=(prob@(F**2)).tolist()))
    return rows

def images(L,W,i,j):
    for rx,ry in product([0,1],repeat=2):
        def flip(a):
            x,y=divmod(a,W)
            return (L-1-x if rx else x)*W+(W-1-y if ry else y)
        a,b=flip(i),flip(j)
        yield min(a,b),max(a,b),rx,ry,1 if a<b else -1

def jobs(L,W):
    pairs={(0,0)}
    for _,_,_,(i,k,j,l) in probes(L,W):
        for a,b in [(i,j),(k,l),(i,l),(k,j)]:
            pairs.add(min(images(L,W,a,b))[:2])
    for y in range(W):
        for x in range(L-3):
            pairs.add(min(images(L,W,x*W+y,(x+3)*W+y))[:2])
    return [(L,W,i,j) for i,j in sorted(pairs)]

def check():
    from phase271base import joint
    from phase270base import Space
    from phase271base import parts as original
    F,q,D,P=basis(3,3,0,7)
    edges=[(int(d.argmax()),int(d.argmin())) for d in D]
    A=Space(edges,P)
    idx=np.flatnonzero(np.all(A.Q==q,axis=1))
    assert sorted(map(tuple,F))==sorted(map(tuple,A.F[idx]))
    for pin in [0,1]:
        H,T=original(A,1-pin)
        sub=lambda B:B[idx][:,idx]
        M=joint(sub(H),[sub(t) for t in T],np.pi/4,1)
        e=eigsh(M,k=1,which='SA',return_eigenvectors=False)[0]
        actual=[t['E'] for t in solve((3,3,0,7)) if t['pin']==pin and t['step']][0]
        assert abs(e-actual)<1e-8
    for i,j in [(7,0),(2,7),(0,5)]:
        assert np.allclose([t['E'] for t in solve((3,3,i,j))],
                           [t['E'] for t in solve((3,3,0,7))],atol=1e-9,rtol=0)
    print('3x3 independent enumeration, energy and symmetry checks passed',flush=True)

if __name__=='__main__':
    check()
    old=np.genfromtxt(root.parent/'phase278'/'energies.csv',delimiter=',',names=True)
    results=[]
    with ProcessPoolExecutor(max_workers=5) as pool:
        for L,W in boxes:
            batch=jobs(L,W)
            for rows in pool.map(solve,batch):
                for t in rows:
                    if W==2 and t['i']!=t['j']:
                        ref=old[(old['L']==L)&(old['i']==t['i'])&(old['j']==t['j'])&
                                (old['step']==t['step'])&(old['g']==1)&(old['pin']==t['pin'])]
                        assert len(ref)==1 and abs(ref['E'][0]-t['E'])<1e-8
                results.extend(rows)
                print(L,W,rows[0]['i'],rows[0]['j'],rows[0]['states'],flush=True)
                save('energies',results)
