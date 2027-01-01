"""Clock, exterior, radial support and vacuum limits."""
from phase296search import *

def limits():
    # Schwarzschild in optical distance, N=1-d/r. For f=0, sqrt(M) is proportional to r.
    r=np.geomspace(1.05,100,300)
    d=.6;N=1-d/r
    w=N/r
    wx=N*(d/r**3-N/r**2)
    regge=w*w-wx+4*N/r**2
    assert np.max(abs(regge-N*(6/r**2-3*d/r**3)))<1e-13
    # In the rigid-rotation limit the shear vanishes, M=f², R'=0 and the
    # independent winding block must be deleted, leaving Phase 295.
    from phase295 import Dipole
    a=Dipole(h=.08,R=60)
    b=Quad(h=.08,R=60)
    assert a.n==b.n
    # Restore the dipole forms directly in the quadrupole builder.
    z=Quad(h=.08,R=60,dipole=True)
    mask=np.flatnonzero(np.arange(4*z.n)%4!=1)
    err=0
    for j in range(6):
        left=mask[:len(mask)-j];right=mask[j:]
        err=max(err,max(abs(z.K[7+right-left,left]-a.band[5+j,:len(mask)-j])))
    print('dipole stiffness difference',err)
    assert err<1e-10

def control(args):
    h,R,scale=args
    obj=Quad(target,k,h,R,False,scale)
    a,u=outgoing(obj,(.994875-2e-9j)/scale,True)
    y=(abs(u)**2*obj.mass).reshape(-1,4)
    cum=np.cumsum(y.sum(axis=1))
    w=a['w']*scale
    gamma=a['gamma']*scale
    total=sum(a[i+'Flux'] for i in 'GYA')
    a.update(frequency=w,damping=gamma,cycles=w/(2*np.pi*gamma),
             median=np.interp(.5,cum,obj.r),peak=obj.r[np.argmax(y[:,3]/np.gradient(obj.r))],
             insideRing=np.interp(.483122,obj.r,cum),insideCore=np.interp(1.5,obj.r,cum),
             inside10=np.interp(10,obj.r,cum))
    for j in 'GYA':a[j+'Share']=a[j+'Flux']/total
    sol=equilibrium(target,k,R)
    C=sol(np.log(R))[4]
    d=R*C+k*(target/100)/R
    a.update(tailD=d,tailEstimate=np.sqrt(1-(d/6)**2),tailPeak=18/d)
    rows=[]
    for r in np.r_[.125,.483122,.655975,1.5,np.arange(2,R,.5)]:
        F,_,_,_,N,A,_=fields(sol,np.log(r))
        nu=N**.5*A
        rows.append(dict(r=r,lapse=nu,properFrequency=w/nu,properDamping=gamma/nu,
                         cumulative=np.interp(r,obj.r,cum),
                         massiveDensity=np.interp(r,obj.r,y[:,3]/np.gradient(obj.r))))
    return a,rows

def fine(args):
    p,g=args
    return outgoing(Quad(p,g,.02,140),.99485-2e-9j)

if __name__=='__main__':
    limits()
    cases=[(.08,100,1),(.08,100,3.7),(.04,140,1),(.02,140,1),(.01,140,1),(.02,180,1)]
    with ProcessPoolExecutor(3) as pool:a=list(pool.map(control,cases))
    save('controls',[v for v,r in a])
    save('profile',a[4][1])
    print(a[4][0])
    assert abs(a[0][0]['damping']/a[1][0]['damping']-1)<1e-4
    with ProcessPoolExecutor(5) as pool:
        save('fine',list(pool.map(fine,[(p,g) for p in (23.6,target,24,25,26) for g in (.1898,.19,.1902)])))
