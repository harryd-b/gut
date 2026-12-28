"""Adaptive Rayleigh-Ritz refinement. Test residuals in full space via thin QR."""
from phase280solve import *
grid=np.unique(np.r_[np.arange(1025)/1024,[x+h for x in [.25,.5,.75] for h in [-.002,-.001,.001,.002]]])
def refine(job):
    i,j,s=job
    F,H,m,A=build(i,j,s)
    d=H.diagonal()
    v=np.repeat(A['V'],m)
    rng=np.random.default_rng(1280)
    mats={}
    def project(order):
        Q=np.empty((len(v),0))
        anchors=[]
        for count in range(30):
            if count<2:x=order[count]
            else:x=grid[res.argmax()]
            anchors.append(x)
            H.setdiag(d+x*v)
            u=eigsh(H,k=1,which='SA',v0=rng.normal(size=len(v)),tol=1e-13,ncv=20)[1][:,0]
            for _ in range(2):u-=Q@(Q.T@u)
            assert np.linalg.norm(u)>1e-13
            Q=np.column_stack([Q,u/np.linalg.norm(u)])
            if count<1:continue
            H.setdiag(d)
            Y=H@Q
            Z=v[:,None]*Q
            G=Q.T@Y
            U=Q.T@Z
            E,C=np.linalg.eigh(G+grid[:,None,None]*U)
            E,C=E[:,0],C[:,:,0]
            # R is a norm-preserving representation of the full residual map.
            R=np.linalg.qr(np.column_stack([Y-Q@G,Z-Q@U]),mode='r')
            res=np.linalg.norm(np.column_stack([C,C*grid[:,None]])@R.T,axis=1)
            if res.max()<3e-9:break
        assert res.max()<3e-9,(job,res.max())
        def avg(a):
            b=Q.T@(np.repeat(a,m)[:,None]*Q)
            return ((C@b)*C).sum(1)
        return E,res,avg(A['B']),avg(A['P']),avg(A['near']),len(anchors)
    e,r,b,p,n,h=project([0.,1.])
    e2,r2,b2,p2,n2,h2=project([1.,0.])
    assert max(abs(e-e2))<1e-8 and max(abs(b-b2))<1e-7 and max(abs(p-p2))<1e-7
    return [dict(i=i,j=j,step=s,label=x,E=e[k],B=b[k],P=p[k],near=n[k],V=b[k]+p[k],
                 res=max(r[k],r2[k]),restart=abs(e[k]-e2[k]),anchors=max(h,h2)) for k,x in enumerate(grid)]
if __name__=='__main__':
    rows=[]
    with ProcessPoolExecutor(max_workers=6) as pool:
        for a in pool.map(refine,[(i,j,s) for s in [0,1] for i,j in sorted(primary)]):
            print(a[0],flush=True)
            rows.extend(a)
            write('refined',rows)
