"""Conservative implicit midpoint evolution on equilibrium optical coordinates."""
from phase293metrics import *
from phase292wave import grid,metric,k,CubicSpline,root,solve_banded
from scipy.linalg.lapack import zgtsv
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
import sys

@lru_cache(None)
def mode(l,h,R):
    x,r,q=grid(target,k,h,R)
    b=metric(r,target,k)[1]
    V=l*(l+1)*q*q
    j=np.searchsorted(r,.483122)
    d=np.searchsorted(r,1.5)
    tab=np.genfromtxt(out.parent/'phase292/waves.csv',names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
    z=tab[(tab.ell==l)&(tab.mass==0)&(tab.R==20)][0]
    # Passive, carrier-matched terminal load on the last lattice site.
    Z=np.sqrt(1-V[-1]/z.omega**2)*np.sqrt(1-h*h*(z.omega**2-V[-1])/4)/h
    mat=np.zeros((3,len(x)),complex)
    mat[0,1:]=mat[2,:-1]=-1/h**2
    rhs=np.zeros(len(x),complex);rhs[j]=1
    def pole(v,vector=False):
        w=complex(*v)
        mat[1]=V+2/h**2-w*w
        mat[1,-1]-=1/h**2+1j*w*Z+.5*(V[-1]-w*w)
        u=solve_banded((1,1),mat,rhs,check_finite=False)
        if vector:return u/u[j]
        f=1/u[j]
        return [f.real,f.imag]
    sol=root(pole,[z.omega,-z.gamma],tol=1e-12)
    w=complex(*sol.x)
    assert w.imag<0 and np.linalg.norm(pole(sol.x))<1e-7
    return r,b,q,V,j,d,Z,w,pole(sol.x,True),z.gamma

def evolve(job,pair=None):
    l,i,z,a,n,h,dt,R=job
    r,b,q,V,j,d,Z,w,psi,gamma=mode(l,h,R)
    M=round(.05/dt)
    effective=2*np.arctan(w*dt/2)/dt
    if a:
        delta=read(n,i,z,a)-read(n,0,0,0)

    def coeff(t):
        if a:
            nu,speed=CubicSpline(radii(n),delta[t])(r).T
            B=1+speed/b
            W=V*(1+nu/(q*r))**2/B
        else:B=np.ones_like(r);W=V.copy()
        edge=B.copy()
        edge[1:]=(B[1:]+B[:-1])*.5
        B[-1]*=2
        W[-1]*=.5
        return np.array([B,W,edge/h**2])
    u=psi.copy();p=-1j*w*u
    p[-1]*=.5
    ref=psi[:d]
    def norm():
        v=u[:d]
        grad=np.empty_like(v);grad[0]=v[0];grad[1:]=v[1:]-v[:-1]
        return .5*np.array([abs(p[:d])**2,abs(v)**2,abs(grad)**2])
    def energy(C):return np.sum(C[:,:d]*norm())
    def action():return -np.vdot(u[:d],p[:d]).imag
    C=coeff(0)
    E=energy(C);J=action()
    work=flux=spin=0.
    meta=dict(ell=l,seed=names[i] if a else 'static',onlyZ=z,amp=a,n=n,h=h,dt=dt,R=R)
    rows=[]
    def record(t,C):
        if pair is not None:pair.record(t,C,u,p,d,E)
        inner=np.vdot(ref,u[:d])
        overlap=abs(inner)**2/(np.vdot(ref,ref).real*np.vdot(u[:d],u[:d]).real)
        rows.append(dict(**meta,t=t,clock=np.sqrt(C[0,j]*C[1,j]/V[j])-1,
            energy=energy(C)/E,work=work/E,flux=flux/E,action=action()/J,spin=spin/J,
            phase=np.angle(inner*np.exp(1j*effective.real*t)),overlap=overlap))
    record(0,C)
    mid=dt/2
    for t in range(1,2001):
        D=coeff(t)
        step=(D-C)/M
        if pair is not None:
            rising=C[0,j]*C[1,j]<V[j]<=D[0,j]*D[1,j]
            if rising:
                alpha=(V[j]-C[0,j]*C[1,j])/(D[0,j]*D[1,j]-C[0,j]*C[1,j])
                hit=round(M*alpha)
                if hit==0:pair.cross((t-1)*.05,C,u,p,d,E,energy(C),flux)
        stepCut=step[:,:d]
        if pair is not None:pair.workstep(stepCut,u,p,.5)
        work+=.5*np.sum(stepCut*norm())
        for s in range(M):
            B,W,G=C+(s+.5)*step
            diag=W+G
            diag[:-1]+=G[1:]
            inv=1/B
            inv[-1]+=mid*Z
            off=(-mid**2*G[1:]).astype(complex)
            rhs=inv*u+mid*p
            _,_,_,y,info=zgtsv(off.copy(),(inv+mid**2*diag).astype(complex),off,rhs,overwrite_dl=1,overwrite_d=1,overwrite_du=1,overwrite_b=1)
            assert info==0
            v=(y-u)/mid
            cut=G[d]*(y[d]-y[d-1])
            if pair is not None:pair.flux-=dt*v[d-1]*cut
            flux-=dt*(v[d-1].conjugate()*cut).real
            spin+=dt*(y[d-1].conjugate()*cut).imag
            u=2*y-u
            p=2*v/B-p
            if pair is not None and rising and s+1==hit:
                at=C+hit*step
                pair.cross((t-1)*.05+hit*dt,at,u,p,d,E,energy(at),flux)
            if pair is not None:pair.workstep(stepCut,u,p,.5 if s==M-1 else 1)
            work+=(.5 if s==M-1 else 1)*np.sum(stepCut*norm())
        C=D
        if t%2==0:record(t*.05,C)
    err=max(abs(y['energy']-1-y['work']+y['flux']) for y in rows)
    angular=max(abs(y['action']-1+y['spin']) for y in rows)
    assert max(err,angular)<1e-7,(job,err,angular)
    last=rows[-1]
    summary=dict(**meta,omega=effective.real,gamma=-effective.imag,refGamma=gamma,
                 error=err,angularError=angular,minOverlap=min(y['overlap'] for y in rows),
                 finalWork=last['work'],finalFlux=last['flux'],finalSpin=last['spin'],
                 phase=last['phase'],lateWork=last['work']-rows[500]['work'],
                 lateFlux=last['flux']-rows[500]['flux'])
    print(job,err,angular,last['work'],last['flux'],flush=True)
    return summary,rows

base=(80,.0125,.005,6)
def jobs():
    for l in [16,32,48,64]:
        yield l,0,0,0,*base
        for i in range(4):
            for z in range(2):
                for a in [.0001,-.0001]:yield l,i,z,a,*base
    for l in (32,64):
        for i,z in [(0,0),(3,1)]:
            for n,h,dt,R,f in [(120,.0125,.005,6,1),(80,.0125,.005,6,.5),(80,.00625,.005,6,1),
                               (80,.0125,.0025,6,1),(80,.0125,.005,10,1)]:
                for sign in (-1,1):yield l,i,z,sign*.0001*f,n,h,dt,R

if __name__=='__main__':
    if 'test' in sys.argv:
        for j in [(64,0,0,0,*base),(32,0,0,.0001,*base)]:print(evolve(j)[0])
    else:
        with ProcessPoolExecutor(8) as pool:
            result=list(pool.map(evolve,jobs()))
        save('summary',[v for v,r in result])
        save('series',[y for v,r in result for y in r if (v['n'],v['h'],v['dt'],v['R'])==base and abs(v['amp'])!=.00005])
