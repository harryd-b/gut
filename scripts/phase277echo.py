"""Compare free midpoint paths with controlled unitary preparation and undoing."""
from phase277base import *
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import diags,eye

def swap(A,h,sign):
    # Only exchange zero with sign on this link when both are allowed.
    idx=np.arange(len(A.v))
    x=np.flatnonzero(A.F[:,h]==0)
    y=A.idx[A.codes[x]+sign*A.keys[h]]
    x=x[y>=0];y=y[y>=0]
    idx[x]=y;idx[y]=x
    assert np.array_equal(idx[idx],np.arange(len(idx)))
    return idx
def move(A,H,path,L):
    end,seq=pathinfo(A,L,path)
    mapping=np.arange(len(A.v))
    for j,s in seq:mapping=swap(A,j,s)[mapping]
    assert mapping[A.idx[A.keys.sum()]]==end
    return end,mapping

rows=[];controls=[]
for L in [2,3]:
    for step in [0,1]:
        A,H=model(L,step*np.pi/4)
        n=len(A.v);dim=H.shape[0];spins=2**A.p
        blank=A.idx[A.keys.sum()]
        u=np.zeros(dim);u[blank]=1
        gauge=np.exp(1j*np.random.default_rng(277).normal(size=dim))
        Hg=diags(gauge)@H@diags(gauge.conj())
        for end,ps in routes(L):
            paths=[move(A,H,p,L) for p in ps]
            for t,cross in times(L,end):
                def U(x):return expm_multiply(-.5j*t*H,x)
                z=U(u)
                selected=[]
                echo=[]
                for k,perm in paths:
                    x=np.zeros(dim,complex)
                    x[k::n]=z[k::n]
                    y=U(x)
                    assert abs(y[blank]-z@x)<1e-10
                    selected.append(y)
                    initial=np.zeros(dim);initial[k]=1
                    final=expm_multiply(-1j*t*H,initial).reshape(spins,n)[:,perm].ravel()
                    assert abs(np.linalg.norm(final)-1)<1e-10
                    echo.append(final)
                for i,j in combinations(range(len(ps)),2):
                    p=selected[i]+selected[j]
                    unfiltered=U(z)
                    rest=z.copy()
                    for h in [i,j]:rest[paths[h][0]::n]=0
                    assert np.linalg.norm(p+U(rest)-unfiltered)<1e-9
                    scaled=expm_multiply(-.5j*(t/4)*(4*H),z-rest)
                    assert np.linalg.norm(p-scaled)<1e-9
                    # Reference: apply the transformed generator on both legs.
                    yg=expm_multiply(-.5j*t*Hg,gauge*u)
                    # Explicit projector avoids relying on numerical zeros.
                    mask=np.zeros(dim,bool)
                    for h in [i,j]:mask[paths[h][0]::n]=True
                    yg[~mask]=0
                    wg=expm_multiply(-.5j*t*Hg,yg)
                    err=np.linalg.norm(wg-gauge*p)
                    assert err<1e-9
                    for h in [i,j]:
                        one=np.zeros_like(yg)
                        one[paths[h][0]::n]=yg[paths[h][0]::n]
                        invariant=expm_multiply(-.5j*t*Hg,one)
                        err=max(err,np.linalg.norm(invariant-gauge*selected[h]))
                    assert err<1e-9
                    shifted=expm_multiply(-.5j*t*(H+1.7*eye(dim)),z-rest)
                    assert np.linalg.norm(shifted-np.exp(-.85j*t)*p)<1e-9
                    identical=fringe(echo[i]/2,echo[i]/2)
                    assert abs(identical[0])<1e-12 and abs(identical[1]-1)<1e-12
                    controls.append([L,step,end,t,i,j,err,abs(unfiltered[blank])**2,abs(p[blank])**2])
                    for protocol,states in enumerate([selected,echo]):
                        for detector,ix in enumerate([blank,slice(blank,None,n),slice(None)]):
                            a,b=[states[h][ix]/(1+protocol) for h in [i,j]]
                            result=fringe(a,b)
                            if not protocol and detector==2:
                                assert result[1]<1e-9
                                result[0]=np.nan  # No measurable phase at zero contrast.
                            assert result[3]<=1+1e-10
                            rows.append([L,step,end,t,cross,i,j,protocol,detector,*result])
        print(L,step,flush=True)
save('echo','L,step,end,t,cross,a,b,protocol,detector,phase,visibility,mean,peak,p0,p90,p180,p270',rows)
save('controls','L,step,end,t,a,b,gaugeError,freeReturn,filteredReturn',controls)
