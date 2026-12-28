"""Finite-resolution measures, moments and exact low eigenpair controls."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse.linalg import eigsh
from phase272ladder import ladder_blocks
from phase275base import vacuum,probes,save,read,previous
ref=read('modes',previous)
grid=np.arange(0,10.001,.02)
times=np.arange(0,8.001,.25)
sigma=.18
summary=[];lines=[];corr=[];low=[]

def measure(H,E,u):
    power=np.vdot(u,u).real
    v=u/np.sqrt(power)
    a=[];b=[];last=np.zeros_like(v)
    for j in range(180):
        y=H@v-E*v
        if j:y-=b[-1]*last
        a.append(np.vdot(v,y).real)
        y-=a[-1]*v
        b.append(np.linalg.norm(y))
        if b[-1]<1e-12:break
        last,v=v,y/b[-1]
    def compute(n):
        w,R=eigh_tridiagonal(a[:n],b[:n-1],lapack_driver='stev')
        p=R[0]**2
        assert w[0]>0 and abs(p.sum()-1)<1e-10
        spec=np.exp(-.5*((grid[:,None]-w)/sigma)**2)@p/(sigma*np.sqrt(2*np.pi))
        return spec,np.exp(-1j*times[:,None]*w)@p,2*power*(p@(1/w)),p@w
    f,t,chi,mu=compute(len(a))
    f0,t0,_,_=compute(min(len(a),120))
    df=max(abs(f-f0));dt=max(abs(t-t0))
    assert abs(mu-a[0])<1e-8 and dt<1e-7
    return [power,mu,b[0],grid[f.argmax()],chi,df,dt],f,t

def main():
    for L,g in [(3,1),(4,1),(4,.5),(4,1.5),(5,1)]:
        A,blocks=ladder_blocks(L)
        E,v=vacuum(blocks,g)
        for m in range(L//2+1):
            H,B=blocks(m,-1,g)
            X=probes(A,v,B,L,m)
            del B
            if m==0 or m*2==L:
                assert np.linalg.norm(H.data.imag)<1e-8
                H=H.real
                X=[X[0].real,X[1].real,X[2].imag]
            if L<5 and g==1:
                w,U=eigsh(H,k=16,which='SA',tol=1e-10,v0=np.random.default_rng(275).normal(size=H.shape[0]))
                o=w.argsort();w=w[o];U=np.linalg.qr(U[:,o])[0]
                errors=np.linalg.norm(H@U-U*w,axis=0)
                assert max(errors)<1e-7
                W=np.array([abs(U.conj().T@x)**2/np.vdot(x,x).real for x in X])
                for i in range(len(w)):
                    low.append([L,m,i,w[i]-E,*W[:,i],errors[i]])
            for i,u in enumerate(X):
                stats,f,t=measure(H,E,u)
                check=ref[(ref['L']==L)&(ref['g']==g)&(ref['step']==1)&(ref['m']==m)]
                if len(check):
                    assert abs(stats[4]-check[['gradChi','curlChi','Zchi'][i]][0])<1e-8
                summary.append([L,g,m,i,2*np.sin(np.pi*m/L),*stats])
                print(L,g,m,i,np.round(stats,7),flush=True)
                lines.extend([L,g,m,i,x,y] for x,y in zip(grid,f))
                corr.extend([L,g,m,i,x,y.real,y.imag] for x,y in zip(times,t))
            del H,X
            save('summary','L,g,m,field,k,power,mean,width,peak,chi,gridError,timeError',summary)
            save('low','L,m,rank,gap,grad,curl,Z,residual',low)
            save('spectra','L,g,m,field,energy,density',lines)
            save('time','L,g,m,field,t,real,imag',corr)

if __name__=='__main__':main()
