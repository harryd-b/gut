"""Null geodesics on each equilibrium. Bracket light rings by extrema of lapse/r."""
from phase291seed import *
from scipy.optimize import brentq,minimize_scalar
from scipy.special import roots_legendre

def metric(r,p,g):
    F,u,V,h,N,A,hy=fields(background(p,g),np.log(r))
    s=p/100;q=rad.charge(F)
    T=u**2+(1-s)*hy**2/r**4
    U=2*np.sin(F)**2+(s*q*q+(1-s)*(q+h)**2)/r**2
    return A*np.sqrt(N)/r,A*N,(1-N+g*(N*T-U))/(2*N)-1
def peak(p,g):
    opt=minimize_scalar(lambda r:-metric(r,p,g)[2],bounds=(.36,.85),method='bounded',options={'xatol':1e-10})
    return opt.x,-opt.fun
def merger(g):
    p=brentq(lambda p:peak(p,g)[1],26,29,xtol=1e-7)
    r,v=peak(p,g)
    print(g,p,r,v,flush=True)
    return dict(kappa=g,s=p/100,r=r,slope=v,omega=metric(r,p,g)[0])

def geodesics(p,g):
    x,m=peak(p,g)
    if m<=0:return
    fun=lambda r:metric(r,p,g)[2]
    r1=brentq(fun,.25,x);r2=brentq(fun,x,1.)
    q1=metric(r1,p,g)[0];q2=metric(r2,p,g)[0]
    for r,kind in [(r1,'stable'),(r2,'unstable')]:
        q,b,slope=metric(r,p,g)
        rings.append(dict(s=p/100,kappa=g,kind=kind,r=r,omega=q,lapse=q*r,period=2*np.pi/q,localPeriod=2*np.pi*r))
    # For 1/impact between the two extrema, a trapped radial libration is allowed.
    for fraction in (.25,.5,.75):
        om=q1+fraction*(q2-q1)
        f=lambda r:metric(r,p,g)[0]-om
        l=brentq(f,.25,r1,xtol=1e-14)
        u=brentq(f,r1,r2,xtol=1e-14)
        for n in (48,96):
            z,wt=roots_legendre(n)
            r=(l+u)/2+(u-l)/2*np.sin(np.pi*z/2)
            dr=(u-l)*np.pi/4*np.cos(np.pi*z/2)
            q,b,_=metric(r,p,g)
            v=np.sqrt(1-(q/om)**2)
            time=2*wt@(dr/(b*v))
            angle=2*wt@(dr*q*q/(om*b*v))
            radial=2*wt@(dr*v/b)
            bound.append(dict(s=p/100,kappa=g,fraction=fraction,n=n,impact=1/om,inner=l,outer=u,
                              time=time,turns=angle/(2*np.pi),radialActionPerEnergy=radial,
                              phaseBalance=radial+angle/om-time))

if __name__=='__main__':
    rings=[];bound=[]
    for p in (23.6,23.7023,target,23.8,23.9,24,25,26,27,28):
        geodesics(p,k)
    for g in (.1898,.1902):geodesics(23.7023,g)
    write('rings',rings);write('trapped',bound)
    with ProcessPoolExecutor(3) as pool:write('merger',list(pool.map(merger,[.1898,.19,.1902])))
