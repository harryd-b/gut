"""Free evolution with a coherent midpoint filter. No separately normalised arms."""
from phase277base import *
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import expm_multiply

def amplitudes(H,start,ids,ts):
    w=np.zeros(H.shape[0]);w[start]=1
    last=np.zeros_like(w)
    a=[];b=[];values=[]
    for _ in range(100):
        values.append(w[ids])
        y=H@w
        if b:y-=b[-1]*last
        a.append(w@y)
        y-=a[-1]*w
        b.append(np.linalg.norm(y))
        if b[-1]<1e-13:break
        last,w=w,y/b[-1]
    def run(n):
        e,V=eigh_tridiagonal(a[:n],b[:n-1],lapack_driver='stev')
        return (np.exp(-.5j*np.outer(ts,e))*V[0])@V.T@np.array(values[:n])
    full=run(len(a))
    err=np.max(abs(full-run(min(75,len(a)))))
    assert err<1e-9,err
    return full,err

arms=[];pairs=[];checks=[]
for L in [2,3,4,5,0]:
    for step,g in [(0,1),(1,1)]+([(1,.5),(1,2)] if L in [2,3] else []):
        A,H=model(L,step*np.pi/4,g)
        assert not A.Q.sum(1).any()
        start=A.idx[A.keys.sum()]
        assert np.all(A.F[start]==0)
        N=len(A.v)
        jobs=list(routes(L))
        ids=[pathinfo(A,L,p)[0] for _,ps in jobs for p in ps]
        assert len(set(ids))==len(ids)
        spin=np.arange(2**A.p)
        ix=(np.array(ids)[:,None]+N*spin).ravel()
        ts=sorted(set(t for end,_ in jobs for t,_ in times(L,end)))
        V,err=amplitudes(H,start,ix,ts)
        if L in [2,3]:
            u=np.zeros(H.shape[0]);u[start]=1
            for i,t in enumerate(ts):
                v=expm_multiply(-.5j*t*H,u)
                np.testing.assert_allclose(V[i],v[ix],atol=1e-11,rtol=1e-9)
                assert abs(np.linalg.norm(v)-1)<1e-10
        checks.append([L,step,g,H.shape[0],err])
        for end,ps in jobs:
            for t,cross in times(L,end):
                amps=[];probs=[]
                for i,path in enumerate(ps):
                    index=ids.index(pathinfo(A,L,path)[0])
                    x=V[ts.index(t)].reshape(-1,len(spin))[index]
                    # H is real symmetric in this basis. The return factor
                    # is the transpose of the forward amplitude, no conjugation.
                    amp=x@x
                    p=np.vdot(x,x).real
                    assert abs(amp)<=p+1e-12
                    amps.append(amp);probs.append(p)
                    arms.append([L,step,g,end,t,cross,i,len(path)-1,p,amp.real,amp.imag])
                for i,j in combinations(range(len(ps)),2):
                    a,b=amps[i],amps[j]
                    values=fringe(a,b)
                    assert values[3]<=probs[i]+probs[j]+1e-10
                    assert abs(wrap(values[0]+np.angle(np.conj(b)*a)))<1e-9
                    pairs.append([L,step,g,end,t,cross,i,j,len(ps[i])-1,len(ps[j])-1,probs[i]+probs[j],*values])
        print(checks[-1],flush=True)
        save('arms','L,step,g,end,t,cross,path,length,selected,real,imag',arms)
        save('fringes','L,step,g,end,t,cross,a,b,lenA,lenB,selected,phase,visibility,mean,peak,p0,p90,p180,p270',pairs)
        save('checks','L,step,g,dimension,error',checks)
        del A,H
