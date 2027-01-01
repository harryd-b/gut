"""Phase 251. Independent Gaussian and line-current checks."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import roots_legendre, beta
from scipy.integrate import quad

pi=np.pi
out=Path(__file__).resolve().parents[1]/'data'/'phase251'
out.mkdir(parents=True,exist_ok=True)
# Normalized Gaussians in 3D: covariance, center.
packets=[
 (np.array([[.7,.2,0],[.2,1.2,.1],[0,.1,.55]]),np.array([.4,-.3,.8])),
 (np.array([[1.3,0,.25],[0,.8,-.15],[.25,-.15,.6]]),np.array([-.7,.4,.1])),
 (np.diag([.55,.95,1.45]),np.array([.2,.7,-.5]))]
# Rows: three f coefficients then three g coefficients.
coeff=np.array([[1,0,0,0,0,0],[0,0,0,1,0,0],[.6,-1,.25,.4,0,-.9],
                [.1,.7,-.2,0,1.,.3],[0,0,1,0,0,0],[0,0,0,0,0,1.]])


def reference():
    # Cartesian Gaussian integration via 1/k = 2/sqrt(pi) int exp(-u^2 k^2) du.
    base=np.zeros((6,6),complex)
    for i,(a,x) in enumerate(packets):
        for j,(b,y) in enumerate(packets):
            z=x-y
            eig,R=np.linalg.eigh(a+b)
            z2=(R.T@z)**2
            def value(u,power=0):
                v=eig+2*u*u
                h=np.exp(-.5*(z2/v).sum())/np.sqrt((2*pi)**3*v.prod())
                return h if not power else h*((1/v).sum()-(z2/v**2).sum())
            for l in (0,1):
                ans,err=quad(value,0,np.inf,args=(l,),epsabs=1e-13,epsrel=1e-12)
                assert err<1e-11
                base[i+3*l,j+3*l]=ans/np.sqrt(pi)
            base[i,3+j]=.5j*value(0)
            base[3+j,i]=-.5j*value(0)
    return coeff@base@coeff.T


def data(n):
    mu,w=roots_legendre(n)
    phi=np.arange(2*n)*pi/n
    theta,z=np.meshgrid(phi,mu)
    r=np.sqrt(1-z*z)
    axes=np.stack([r*np.cos(theta),r*np.sin(theta),z],axis=-1).reshape(-1,3)
    k,v=roots_legendre(2*n)
    k=7*(k+1)
    weights=np.repeat(w/(4*n),2*n)[:,None]*(v*7*k/(2*pi))
    return axes,k,weights


def check(n):
    axes,k,W=data(n)
    K=k[None,:,None]
    # Plane marginal of a multivariate normal is a 1D normal.
    M=np.stack([np.exp(-.5*(axes@a*axes).sum(1)[:,None]*k**2-1j*(axes@x)[:,None]*k)
                for a,x in packets],axis=-1)
    F,G=M@coeff[:,:3].T,M@coeff[:,3:].T
    H=(F+1j*K*G)/np.sqrt(2*pi)
    def invert(A):
        other=np.roll(A.reshape(n,2*n,len(k),-1)[::-1],n,axis=1).reshape(A.shape).conj()
        return np.sqrt(2*pi)*(A+other)/2,np.sqrt(2*pi)*(A-other)/(2j*K)
    def err(x): return np.max(abs(x))
    f,g=invert(H)
    t=1.37
    ft,gt=invert(H*np.exp(1j*t*K))
    loc=np.array([.17,-.5,.33])
    shift=np.exp(-1j*(axes@loc)[:,None,None]*K)
    fs,gs=invert(H*shift)
    errors=[err(f-F),err(g-G),err(ft-F*np.cos(K*t)+K*G*np.sin(K*t)),
            err(gt-G*np.cos(K*t)-F*np.sin(K*t)/K),err(fs-F*shift),err(gs-G*shift)]
    # Negative hemisphere alone can carry a full vector in the completion.
    hidden=H*(axes[:,2]<0)[:,None,None]
    hf,hg=invert(hidden)
    assert err(hidden[axes[:,2]>0])==0 and err(hf)>.01 and err(hg)>.01
    assert err(hf+1j*K*hg-np.sqrt(2*pi)*hidden)<1e-12
    def gram(A): return A.reshape(-1,6).conj().T@(W[:,:,None]*A).reshape(-1,6)
    obs=gram(H)
    truth=reference()
    twist=gram(H*np.exp(1j*(.37+.2*K**2)))
    row=[n,*errors,err((obs-truth).real),2*err((obs-truth).imag),err(twist-obs)]
    assert max(errors)<1e-10
    if n==32:
        assert max(row[6:])<1e-8
        with (out/'pairs.csv').open('w',newline='') as s:
            wr=csv.writer(s,lineterminator='\n')
            wr.writerow('i j direct_cov line_cov direct_ccr line_ccr'.split())
            for i,j in np.ndindex(obs.shape):
                wr.writerow([i,j,truth[i,j].real,obs[i,j].real,2*truth[i,j].imag,2*obs[i,j].imag])
    return row


if __name__=='__main__':
    with (out/'global.csv').open('w',newline='') as s:
        wr=csv.writer(s,lineterminator='\n')
        wr.writerow('order inverse_f inverse_g evolved_f evolved_g shifted_f shifted_g cov_err ccr_err phase_err'.split())
        for n in (12,20,32):
            row=check(n)
            print(row)
            wr.writerow(row)
