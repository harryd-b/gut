"""Exploratory imposed TM standing wave, coupled through the degree current."""
from phase298motion import *
from scipy.special import j0,j1
kz=.3;kp=.4;omega=np.hypot(kz,kp)
def moment(job):
    d,h,n=job
    r,dr,w,mu,wt,x,Y,Z=mesh(h,1,n)
    vol=2*np.pi*np.sqrt(share)*(w*r*r)[:,None]*wt
    A,V=tangents(x,d,relaxed)
    q=charge(A)
    jr=(V*np.cross(A[...,1,:],A[...,2,:])).sum(-1)/(2*np.pi**2)
    jz=(V*np.cross(A[...,0,:],A[...,1,:])).sum(-1)/(2*np.pi**2)
    ez=np.exp(1j*kz*x[...,2])*vol
    az=j0(kp*x[...,0])*ez
    ar=-1j*(kz/kp)*j1(kp*x[...,0])*ez
    c=np.sum(q*az);a=np.sum(jr*ar+jz*az)
    return dict(d=d,h=h,n=n,Ccos=c.real,Csin=-c.imag,Dcos=a.real,Dsin=-a.imag)

def integrate(m,h,v,amp,phi):
    a=profile('relaxed',h)
    A,M,U=a['CC'],a['relative'],a['energy']
    q=[CubicSpline([z['d'] for z in m],[z[key] for z in m]) for key in ['Ccos','Csin','Dcos','Dsin']]
    def rhs(t,y):
        c,d,P,p,W,I=y
        u=P/A(d);w=p/M(d)
        arg=kz*c+phi
        C,S=np.cos(arg),np.sin(arg)
        ac=C*q[0](d)+S*q[1](d)
        ad=C*q[2](d)+S*q[3](d)
        F=amp*np.cos(omega*t)*(kz*(-S*q[2](d)+C*q[3](d))-C*q[0](d,1)-S*q[1](d,1))
        E=amp*omega*np.sin(omega*t)
        force=F*w+E*ac
        return [u,w,force,.5*(u*u*A(d,1)+w*w*M(d,1))-U(d,1)-F*u+E*ad,E*(u*ac+w*ad),force]
    initial=[0,8,A(8)*v,0,0,0]
    sol=solve_ivp(rhs,[0,30],initial,method='DOP853',rtol=1e-10,atol=1e-13,max_step=.15)
    assert sol.success
    c,d,P,p,W,I=sol.y
    E=U(d)+.5*(P**2/A(d)+p**2/M(d))
    err=max(abs(E-E[0]-W))
    speed=max(abs(P/A(d))+abs(p/M(d))/2)
    assert err<1e-8 and speed<.2
    return dict(h=h,v=v,amp=amp,phase=phi,endC=c[-1],endD=d[-1],finalVelocity=P[-1]/A(d[-1]),
                impulse=P[-1]-P[0],work=W[-1],budgetError=err,maxSpeed=speed)

if __name__=='__main__':
    jobs=[(d,h,n) for h,n in [(.04,144),(.02,208)] for d in np.arange(4,9.01,.25)]
    with ProcessPoolExecutor(4) as pool:m=list(pool.map(moment,jobs))
    save('overlap',m)
    rows=[integrate([z for z in m if z['h']==h],h,v,amp,phi)
          for h in [.04,.02] for v in [-.04,0,.04] for amp,phi in [(0,0),(.001,0),(.001,np.pi/2),(.001,np.pi),(.0005,np.pi/2)]]
    save('driven',rows)
    for r in rows:
        if r['h']==.02:print(r['v'],r['amp'],r['phase'],r['endC'],r['endD'],r['finalVelocity'])
    print('budget',max(r['budgetError'] for r in rows))
