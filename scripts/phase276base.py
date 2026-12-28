"""Shared conventions. Indices 0,1,2 encode charge -1,0,+1."""
from phase274base import strip,lowest,root as earlier
from phase271base import Space,links,P,parts,joint
from scipy.linalg import eigh_tridiagonal
import numpy as np
root=earlier.parent/'phase276'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.15g')
def read(name,phase=276):
    return np.genfromtxt(root.parent/('phase'+str(phase))/(name+'.csv'),delimiter=',',names=True)
def model(L,theta=np.pi/4,g=1,s=0):
    A=Space(*((links,P) if L==0 else strip(L)),s)
    H=joint(*parts(A),theta,g)
    return A,H
def ground(A,H):
    start=np.random.default_rng(276).normal(size=H.shape[0])*1e-5
    start[:len(A.v)]+=A.v
    return lowest(H,start)

times=np.arange(1601)*.005
def table(Q,prob,j):
    p=np.bincount(3*(Q[:,0]+1)+Q[:,j]+1,prob,minlength=9).reshape(3,3)
    assert p.min()>0 and abs(p.sum()-1)<1e-9
    product=p.sum(1)[:,None]*p.sum(0)[None,:]
    I=np.sum(p*np.log(p/product))
    def odds(b):
        return -np.log(b[2,2]*b[0,0]/(b[2,0]*b[0,2]))/4
    assert abs(odds(product))<1e-12
    return [odds(p),I,I/np.log(9),*p.ravel()]
def crossing(t,a,level):
    idx=np.flatnonzero(a>=level)
    if not len(idx):return np.nan
    i=idx[0]
    assert i>0
    return t[i-1]+(t[i]-t[i-1])*(level-a[i-1])/(a[i]-a[i-1])
def arrivals(a):
    peak=max(a)
    out=[crossing(times,a,c*peak) for c in [.05,.2,.5]]
    coarse=crossing(times[::2],a[::2],.2*max(a[::2]))
    early=crossing(times,a,.2*max(a[:801]))
    return [peak,*out,crossing(times,a,.01),abs(coarse-out[1]),early]

def response(A,H,E,v,field):
    # All receiver overlaps from one source Krylov basis. Centre the
    # observables, including q^2, before computing the variances.
    prob=(v**2).reshape(-1,len(A.v)).sum(0)
    F=A.Q.astype(float)**field
    F-=prob@F
    F/=np.sqrt(prob@(F*F))
    u=(v.reshape(-1,len(A.v))*F[:,0]).ravel()
    assert abs(u@u-1)<1e-9
    last=np.zeros_like(u)
    a=[];b=[];samples=[]
    for j in range(200):
        samples.append((u*v).reshape(-1,len(A.v)).sum(0)@F)
        x=H@u-E*u
        if j:x-=b[-1]*last
        a.append(u@x)
        x-=a[-1]*u
        b.append(np.linalg.norm(x))
        if b[-1]<1e-12:break
        last,u=u,x/b[-1]
    def run(n):
        w,U=eigh_tridiagonal(a[:n],b[:n-1],lapack_driver='stev')
        return 2*((np.array(samples[:n]).T@U)*U[0])@np.sin(np.outer(w,times))
    R=run(len(a))
    err=np.max(abs(R-run(min(len(a),165))))
    assert err<1e-7,err
    return R,err
