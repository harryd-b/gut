"""Four-site cancellation and predictions made without changing the fitted scale."""
from phase278base import *
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist
a=read('energies')
assert len(a)==928 and max(a['residual'])<1e-8
rows=[];fits=[];slopes=[]
rng=np.random.default_rng(278)
for L in [4,3,5,0]:
    edges,_,points=geometry(L)
    n=len(points)
    eye=np.eye(n)
    D=np.array([eye[i]-eye[j] for i,j in edges])
    lap=D.T@D
    R=cdist(points,points)
    inv=-1/(R+eye)+eye
    G=-np.linalg.pinv(lap)
    adj=np.diag(np.diag(lap))-lap
    dist=shortest_path(adj,directed=False)
    bias=rng.normal(size=(n,1))+rng.normal(size=(1,n))
    contrasts=[]
    for i,j,k,l in combinations(range(n),4):
        contrasts.extend([(i,j,k,l),(i,k,j,l),(i,l,j,k)])
    i,k,j,l=np.array(contrasts).T
    def delta(M):return M[i,j]+M[k,l]-M[i,l]-M[k,j]
    X=np.column_stack([delta(inv),delta(G),delta(dist)])
    np.testing.assert_allclose(delta(bias),0,atol=1e-12)
    for pin in [0,1]:
        for g in [1,.5,2]:
            for step in ([0,1,2] if g==1 else [1]):
                def energy(step):
                    b=a[(a['L']==L)&(a['g']==g)&(a['step']==step)&(a['pin']==pin)]
                    assert len(b)==n*(n-1)//2
                    M=np.zeros((n,n))
                    M[b['i'].astype(int),b['j'].astype(int)]=b['E']
                    return M+M.T
                M=energy(step) if step<2 else energy(1)-energy(0)
                d=delta(M)
                np.testing.assert_allclose(delta(M+bias),d,atol=1e-11)
                # Recover both row slopes from four output settings for ideal arms.
                measured=[]
                for origin in [i,k]:
                    arms=np.exp(-1j*M[origin[:,None],np.stack([j,l],axis=1)][:,:,None]*times)/np.sqrt(2)
                    probs=abs(arms[:,0,:,None]+arms[:,1,:,None]*np.exp(1j*angles))**2/2
                    Z=probs[:,:,0]-probs[:,:,2]+1j*(probs[:,:,3]-probs[:,:,1])
                    assert np.max(abs(np.abs(Z)-1))<1e-10
                    assert np.max(abs(M[origin,j]-M[origin,l]))*(times[1]-times[0])<np.pi
                    y=np.unwrap(np.angle(Z),axis=1)
                    measured.append(y@(times-times.mean())/np.sum((times-times.mean())**2))
                np.testing.assert_allclose(measured[0]-measured[1],d,atol=1e-10)
                for sites,u,v,z,x in zip(contrasts,*measured,d,X):
                    rows.append([L,pin,g,step,*sites,u,v,z,*x])
                for idx,x in enumerate(X.T):
                    local=x@d/(x@x)
                    if L==4:slopes.append((pin,g,step,idx,local))
                    coef=next(v for p,h,s,m,v in slopes if (pin,g,step,idx)==(p,h,s,m))
                    rms=lambda y:np.mean(y*y)**.5
                    size=rms(d)
                    rel=lambda y:rms(y)/size if size>1e-10 else np.nan
                    fits.append([L,pin,g,step,idx,len(d),size,local,coef,rms(d-coef*x),rel(d-coef*x),rel(d-local*x)])
save('contrasts','L,pin,g,case,i,k,j,l,slopeI,slopeK,contrast,inverse,graph,string',rows)
save('fits','L,pin,g,case,law,count,rms,local,trained,error,relative,bestRelative',fits)
for p in [0,1]:
    print('pin',p)
    print(np.round([r for r in fits if r[1]==p and r[2]==1 and r[3]==1],5))
