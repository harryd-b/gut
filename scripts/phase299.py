"""Retarded azimuthal mode driven by the relaxed Phase 298 pair."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import j0,j1,jn_zeros,roots_legendre
from scipy.interpolate import CubicSpline
from phase298 import tangents, relaxed, share
from phase298motion import profile
from phase291seed import fields, background, target, k

out=Path(__file__).resolve().parents[1]/'data'/'phase299'
out.mkdir(exist_ok=True)
K=.4
R=jn_zeros(1,1)[0]/K
f=profile('relaxed',.02)
A,M,U=(f[key] for key in ('CC','relative','energy'))

def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def project(z,d,n):
    x,w=roots_legendre(n)
    r=(1+x)*R/2
    pts=np.zeros((len(z),n,3))
    pts[:,:,0]=r
    pts[:,:,2]=z[:,None]
    a,v=tangents(pts,d,relaxed)
    current=(v*np.cross(a[:,:,2],a[:,:,0])).sum(-1)/(2*np.pi**2)
    weight=np.sqrt(share)*np.pi*R*w*r*j1(K*r)/(np.sqrt(np.pi)*R*abs(j0(K*R)))
    taper=.5+.5*np.cos(np.pi*np.clip(abs(z)-5,0,1))
    return (current@weight)*taper

def setup():
    global coeff,delta
    z=np.linspace(-6,6,481)
    ds=np.linspace(5.5,8.5,61)
    g=np.array([project(z,d,64) for d in ds])
    green=np.exp(-K*abs(z[:,None]-z))/(2*K)
    dm=((g@green)*g).sum(1)*.025**2
    delta=CubicSpline(ds,dm,extrapolate=False)
    coeff=CubicSpline(ds,CubicSpline(z,g,axis=1).c.transpose(2,0,1))
    rows=[]
    for d in (6,7,8):
        s=g[round((d-5.5)*20)]
        err=np.linalg.norm(s-project(z,d,100))/np.linalg.norm(s)
        rows.append(dict(d=d,peak=max(abs(s)),radialError=err,subtraction=delta(d),mass=M(d)))
        assert err<1e-4 and max(abs(s-s[::-1]))<1e-14
    save('projection',rows)
    print(rows,flush=True)

def source(x,d):
    # Evaluate translated cubic and its exact centre derivative.
    y=np.clip(x+6,0,12)
    i=np.minimum((40*y).astype(int),479)
    a,b,c,e=coeff(d)[np.arange(len(d))[:,None],:,i].transpose(2,0,1)
    t=y-i*.025
    mask=abs(x)<6
    return mask*(((a*t+b)*t+c)*t+e),mask*(-(3*a*t+2*b)*t-c)

def evolve(L,h,warp,centres,speeds,free=False,record=False,displacement=False):
    dt=h/2
    z=np.arange(-round(L/h),round(L/h)+1)*h
    b=nu=np.ones_like(z)
    if warp:
        *_,N,lapse,_=fields(background(target,k),np.log(np.hypot(z,1)))
        b=lapse*N
        nu=lapse*np.sqrt(N)
    edge=(b[1:]+b[:-1])/2
    pot=nu**2*K**2/b
    C,u=np.broadcast_arrays(np.atleast_1d(centres),np.atleast_1d(speeds))
    n=C.size
    state=np.zeros((n,5+2*z.size))
    state[:,:4]=np.column_stack([C,C*0+8.,u,C*0])
    origin=C if displacement else 0
    state[:,0]-=origin
    def split(y):
        return (*y[:,:4].T,*np.split(y[:,5:],2,axis=1))
    def rhs(y):
        c,d,u,v,q,p=split(y)
        g,gc=source(z-(c+origin)[:,None],d)
        if free:
            g*=0
            gc*=0
        qt=p*b
        pt=np.zeros_like(p)
        pt[:,1:-1]=np.diff(edge*np.diff(q,axis=1),axis=1)/h**2
        pt+=g*v[:,None]-pot*q
        force=h*(gc*q).sum(1)
        m=M(d)-(0 if free else delta(d))
        mp=M(d,1)-(0 if free else delta(d,1))
        du=v*(force-A(d,1)*u)/A(d)
        dv=(.5*(A(d,1)*u*u-mp*v*v)-U(d,1)-u*force-h*(g*qt).sum(1))/m
        return np.column_stack([u,v,du,dv,h*v*(g*qt).sum(1),qt,pt])
    history=[]
    drive=[]
    probe=[]
    steps=round(30/dt)
    for i in range(steps+1):
        if record:
            c,d,u,v,q,p=split(state)
            g,_=source(z-c[:,None],d)
            drive.append(g[0]*v[0])
            probe.append(q[0,round((L+8)/h)])
            if i%round(.5/dt)==0:
                field=h/2*((p*p*b+q*q*pot).sum(1)+(edge*(np.diff(q,axis=1)/h)**2).sum(1))
                mech=.5*(A(d)*u*u+(M(d)-delta(d))*v*v)+U(d)
                mom=-.5*(p[:,1:-1]*(q[:,2:]-q[:,:-2])).sum(1)
                # Oscillator phase at the moving centre, using a fixed coordinate frequency.
                wave=CubicSpline(z,q+1j*p*b/K,axis=1)
                amp=wave(c).diagonal()
                slope=wave(c,1).diagonal()
                for j in range(n):
                    history.append(dict(L=L,h=h,warp=int(warp),launch=speeds[j],t=i*dt,C=c[j],d=d[j],
                        speed=u[j],rate=v[j],waveEnergy=field[j],work=state[j,4],total=field[j]+mech[j],
                        waveP=mom[j],totalP=A(d[j])*u[j]+mom[j],amplitude=abs(amp[j]),
                        phase=np.angle(amp[j]),phaseSpeed=(slope[j]/amp[j]).imag/A(d[j]) if abs(amp[j])>1e-15 else np.nan))
        if i==steps:
            break
        a=rhs(state)
        r=rhs(state+dt*a/2)
        s=rhs(state+dt*r/2)
        state+=dt/6*(a+2*r+2*s+rhs(state+dt*s))
    assert np.isfinite(state).all() and np.max(abs(state[:,0]+origin))+6<L
    return state[:,:4],z,split(state)[4],history,np.array(drive),np.array(probe),b

if __name__=='__main__':
    setup()
    print(evolve(9,.1,True,0,[-.04,0,.04],record=True)[3][-1])
