"""Binary receiver and half-sided inclusion diagnostics."""
import csv
import numpy as np
from scipy.linalg import expm, block_diag
from scipy.special import ndtr
from phase249a import table, OUT, probes
from phase184_modular import clock


def chain(tab,s,d):
    sites=np.arange(0,d+1,s)
    delta=sites[None,:]-sites[:,None]
    a=tab[:,abs(delta)]
    a[:,delta<0]=a[:,delta<0].swapaxes(2,3)
    return a.transpose(0,1,3,2,4).reshape(2,2*len(sites),-1)


def check(tab,rate,s,d,order,bw,cw):
    X,Y=chain(tab,s,d)
    n=len(X)
    G,_=clock(X,Y)
    scale=np.sqrt(np.r_[np.diag(X),np.diag(Y)])
    H=G*scale[None,:]/scale[:,None]
    rc=[n-2,2*n-2]
    # Independent product-site generator, all sites uncorrelated.
    L,_=clock(X[:2,:2],Y[:2,:2])
    P=block_diag(*([L]*(n//2)))
    assert np.all(expm(.1*rate*P)[-4:,0]==0)
    D=np.linalg.cholesky(X)
    sq,U=np.linalg.eigh(D.T@Y@D)
    nu=np.sqrt(sq)
    S=D@U
    T=np.linalg.inv(S)
    w=rate*np.log1p(1/(nu-.5))
    for t in (0.,.1,d/2,d):
        z=expm(t*rate*H)[rc]
        np.testing.assert_allclose(z@((block_diag(X,Y)/scale[:,None])/scale[None,:])@z.T,np.eye(2),atol=1e-9)
        signal=z[:,0]
        exact=[(S[-2]*np.cos(w*t))@T[:,0],
               -(T[:,-2]*nu*np.sin(w*t))@T[:,0]*scale[0]/scale[-2]]
        np.testing.assert_allclose(signal,exact,rtol=0,atol=2e-10)
        gain=np.linalg.norm(signal)
        if t==0: assert gain==0
        if 0<t<d-1: assert gain>1e-9
        bw.writerow([order,s,d,t,*signal,gain,ndtr(gain),ndtr(abs(signal[1])),.5,rate*H[-2,0]])
    # Each row of the Heisenberg map represents one evolved observable.
    outside=[0,1,n,n+1]
    inside=np.delete(np.arange(2*n),outside)
    def leak(M): return np.linalg.norm(M[np.ix_(inside,outside)],ord=2)
    slope=leak(H)
    assert slope>0
    for u in (.00001,.01,.1):
        plus,minus=[leak(expm(sign*u*H)) for sign in (1,-1)]
        np.testing.assert_allclose(plus,minus,rtol=1e-10)
        if u<.001: np.testing.assert_allclose(plus/u,slope,rtol=1e-7)
        cw.writerow([order,s,d,u,slope,plus,minus])


def dilation(a,u,x):
    return a+np.exp(-2*np.pi*u)*(x-a)


if __name__=='__main__':
    with (OUT/'bit.csv').open('w',newline='') as f,(OUT/'nesting.csv').open('w',newline='') as g:
        bw,cw=[csv.writer(h,lineterminator='\n') for h in (f,g)]
        bw.writerow('order spacing d wave_t q p gain success p_only product p_derivative'.split())
        cw.writerow('order spacing d modular_t slope positive negative'.split())
        for order in (16,32):
            tab,rate=table(128,order)
            if order==32:
                for d in (1,2,4):
                    X,Y,*_=probes(.5,d,128,.000625)
                    err=np.max(abs(tab[:,d]-[X[:2,2:],Y[:2,2:]]))
                    print('Fourier check',d,err)
                    assert err<1e-8
            for s in (1,2,4):
                for d in (8,32,64,128):
                    check(tab,rate,s,d,order,bw,cw)
    with (OUT/'halfline.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('offset modular_t inner_edge shift max_error'.split())
        x=np.linspace(-10,10,101)
        for a in (.5,1.,2.):
            for u in (-.25,-.1,.1,.25):
                edge=dilation(0,u,a)
                assert (edge>a)==(u<0)
                shift=a*(1-np.exp(-2*np.pi*u))
                err=np.max(abs(dilation(a,u,dilation(0,-u,x))-x-shift))
                assert err<1e-12
                out.writerow([a,u,edge,shift,err])
