"""Axial collective coordinates and conservative near-zone vector response."""
from pathlib import Path
import numpy as np,csv,sys
from scipy.special import roots_legendre
from scipy.linalg import solve_banded
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from phase297geometry import field,density
out=Path(__file__).resolve().parents[1]/'data'/'phase298'
f2=1/(4*np.pi)**2
share=.2375

def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)

def frame(x):
    # Imaginary part of u^{-1} partial_i u, with u the Phase 297 stereographic profile.
    b=np.sqrt(1+(x*x).sum(-1))
    y=b[...,None]*x
    t=(y*y).sum(-1)
    eye=np.eye(3)
    dy=b[...,None,None]*eye+x[...,None,:]*x[...,None]/b[...,None,None]
    return (2*(t-1)[...,None,None]*dy-4*((dy@y[...,None])*y[...,None,:]+np.cross(y[...,None,:],dy)))/(1+t)[...,None,None]**2

@lru_cache(None)
def equilibrium():
    from phase282core import solve
    return solve(share,5e-5,80,2e-8)

def relaxed(x):
    r=np.linalg.norm(x,axis=-1)
    F,u=equilibrium().sol(np.log(np.clip(r,5e-5,80)))[:2]
    F*=np.minimum(1,80/r)**2
    u*=np.minimum(1,80/r)**2
    n=x/r[...,None]
    nn=n[...,None,:]*n[...,None]
    return (u[...,None,None]*nn+np.sin(F)[...,None,None]*(
        np.cos(F)[...,None,None]*(np.eye(3)-nn)-np.sin(F)[...,None,None]*np.cross(n[...,None,:],np.eye(3))))/r[...,None,None]

def tangents(x,d,model=frame):
    off=np.array([0,0,d/2])
    a=model(x+off)
    b=model(x-off)[...,[1,0,2]]*np.array([-1,1,1])
    return a-b,(a[...,2,:]+b[...,2,:])/2

def charge(A):
    return -np.sum(A[...,0,:]*np.cross(A[...,1,:],A[...,2,:]),-1)/(2*np.pi**2)

def check():
    x=np.random.default_rng(298).normal(size=(200,3))
    for d in (1,4,8):
        A,D=tangents(x,d)
        q,e=density(x,d,1e-5)
        V=(field(x,d+1e-5)-field(x,d-1e-5))/2e-5
        assert np.max(abs(charge(A)-q))<1e-8
        assert np.max(abs((A*A).sum((-1,-2))/2-e))<1e-7
        assert np.max(abs((V*V).sum(-1)-(D*D).sum(-1)))<1e-8

@lru_cache(None)
def mesh(h,L,n):
    r=np.r_[np.arange(1,round(16/h)+1)*h,16*np.geomspace(1,128,201)[1:]]
    dr=np.diff(np.r_[0,r])
    w=(dr+np.r_[dr[1:],0])/2
    mu,wt=roots_legendre(n)
    v=np.sqrt(1-mu**2)
    x=r[:,None,None]*np.column_stack([v,mu*0,mu])
    p=np.polynomial.legendre.legvander(mu,L)
    ell=np.arange(L+1)
    norm=np.sqrt((2*ell+1)/(4*np.pi))
    y=p*norm
    z=np.zeros_like(y)
    z[:,1:]=(mu[:,None]*p[:,1:]-p[:,:-1])/v[:,None]*np.sqrt(ell[1:]/(ell[1:]+1))*norm[1:]
    return r,dr,w,mu,wt,x,2*np.pi*wt[:,None]*y,2*np.pi*wt[:,None]*z

def project(job):
    d,h,L,n,*opt=job
    model=relaxed if opt else frame
    r,dr,w,mu,wt,x,Y,Z=mesh(h,L,n)
    vol=2*np.pi*(w*r*r)[:,None]*wt
    A,V=tangents(x,d,model)
    q=charge(A)
    eps=2e-5
    dq=(charge(tangents(x,d+eps,model)[0])-charge(tangents(x,d-eps,model)[0]))/(2*eps)
    J=[]
    for i in range(3):
        J.append(np.sum(V*np.cross(A[...,(i+1)%3,:],A[...,(i+2)%3,:]),axis=-1)/(2*np.pi**2))
    dipole=-np.sum(vol*q*x[...,2])
    ddipole=-np.sum(vol*dq*x[...,2])
    Jerror=abs(np.sum(vol*J[2])+ddipole)
    C=-A[...,2,:]
    inner=lambda a,b:f2*np.sum(vol*(a*b).sum(-1))
    sigma=f2*.5*np.sum(vol*(A*A).sum((-1,-2)))
    mcc=inner(C,C);mdd=inner(V,V);mcd=inner(C,V)
    # Modes q, J_z, J_cyl, J_phi and time derivatives for unit relative and CM speeds.
    # Translation uses qdot=-partial_z q.
    dz=np.array([0.,0.,eps])
    qt=(charge(tangents(x-dz,d,model)[0])-charge(tangents(x+dz,d,model)[0]))/(2*eps)
    sources=np.stack([q@Y,J[2]@Y,J[0]@Z,J[1]@Z,dq@Y,qt@Y],axis=-1)*r[:,None,None]
    outrow=dict(d=d,h=h,L=L,n=n,dipole=dipole,dDipole=ddipole,net=np.sum(vol*q),
                continuity=Jerror,sigma=sigma,sigmaCC=mcc,sigmaDD=mdd,sigmaCD=mcd)
    total=sigma;vir=sigma
    for mass,c,label in [(0,share,'em'),(1,1-share,'heavy')]:
        integral=np.zeros(6)
        for l in range(L+1):
            # u=r phi. The outer load for a Coulomb multipole is l/R.
            band=np.zeros((3,len(r)))
            band[0,1:]=band[2,:-1]=-1/dr[1:]
            band[1]=1/dr+np.r_[1/dr[1:],0]+w*(mass+l*(l+1)/r**2)
            band[1,-1]+=mass if mass else l/r[-1]
            rhs=w[:,None]*sources[:,l]
            u=solve_banded((1,1),band,rhs,check_finite=False)
            Q,T,JR,JP,Dt,Ct=u.T
            integral+=np.array([Q@rhs[:,0],T@rhs[:,1]+JR@rhs[:,2]+JP@rhs[:,3],w@(Dt*Dt),w@(Ct*Ct),w@(Dt*Ct)-T@rhs[:,0],w@(Q*Q)])
            if not mass and l>=1:
                integral[2:5]+=r[-1]/(2*l-1)*np.array([Dt[-1]**2,Ct[-1]**2,Dt[-1]*Ct[-1]])
        U=c*integral[0]/2
        total+=U
        vir-=U+c*mass*integral[5]
        mcc+=c*(integral[0]-integral[3])
        mdd+=c*(integral[1]-integral[2])
        mcd-=c*integral[4]
        outrow[label]=U
    outrow.update(energy=total,virial=vir,CC=mcc,DD=mdd,CD=mcd,relative=mdd-mcd*mcd/mcc)
    assert mcc>0 and outrow['relative']>0
    return outrow

if __name__=='__main__':
    check()
    if 'test' in sys.argv:
        for j in [(4,.05,48,96),(8,.05,48,96),(8,.025,80,144)]:print(project(j),flush=True)
    elif 'relaxed' in sys.argv:
        ds=np.unique(np.r_[np.arange(3,10.01,.25),np.hypot([4,6,8],2)])
        jobs=[(d,*cfg,1) for cfg in [(.04,100,144),(.02,152,208)] for d in ds]
        jobs.extend((d,.0125,200,256,1) for d in [4,6,8,10,*np.hypot([4,6,8],2)])
        with ProcessPoolExecutor(4) as pool:rows=list(pool.map(project,jobs))
        save('relaxed',rows)
        print(len(rows),max(z['continuity'] for z in rows),max(abs(z['CD']) for z in rows))
    else:
        ds=np.unique(np.r_[np.arange(3,10.01,.125),np.hypot([4,6,8],2)])
        jobs=[(d,*cfg) for cfg in [(.05,48,96),(.025,80,144)] for d in ds]
        jobs.extend((d,.0125,100,192) for d in [4,6,8,10,*np.hypot([4,6,8],2)])
        with ProcessPoolExecutor(5) as pool:rows=list(pool.map(project,jobs))
        save('projection',rows)
        print(len(rows),max(z['continuity'] for z in rows),max(abs(z['CD']) for z in rows))
