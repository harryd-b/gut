"""Spatially closed null orbit and independent affine integration check."""
from phase291rings import metric,peak
from phase291seed import *
from scipy.optimize import brentq
from scipy.special import roots_legendre
from scipy.integrate import solve_ivp

def read(name):
    return np.genfromtxt(folder/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
def loop(p,g):
    a=peak(p,g)[0]
    slope=lambda r:metric(r,p,g)[2]
    r1=brentq(slope,.25,a);r2=brentq(slope,a,1.)
    q1=metric(r1,p,g)[0];q2=metric(r2,p,g)[0]
    def path(f,n=80):
        q0=q1+f*(q2-q1)
        func=lambda r:metric(r,p,g)[0]-q0
        lo=brentq(func,.2,r1,xtol=1e-14)
        hi=brentq(func,r1,r2,xtol=1e-14)
        z,w=roots_legendre(n)
        r=(lo+hi)/2+(hi-lo)/2*np.sin(z*np.pi/2)
        dr=(hi-lo)*np.pi/4*np.cos(z*np.pi/2)
        q,b,_=metric(r,p,g)
        v=np.sqrt(1-(q/q0)**2)
        T=2*w@(dr/(b*v))
        turns=w@(dr*q*q/(q0*b*v))/np.pi
        return turns,T,lo,hi,1/q0
    f=brentq(lambda f:path(f)[0]-2,.1,.99,xtol=1e-9)
    turns,T,lo,hi,L=path(f,120)
    def orbit(l,y):
        r,vel,phi,time=y
        F,u,V,h,N,A,hy=fields(background(p,g),np.log(r))
        q,b,S=metric(r,p,g)
        ar=g*(u*u+(1-p/100)*hy**2/r**4)/r
        return [vel,(-L**2*q*q*S/r-(1-L**2*q*q)*ar)/A**2,L/r**2,1/(A*A*N)]
    def back(l,y):return y[2]-4*np.pi
    back.terminal=True
    ans=solve_ivp(orbit,[0,10],[lo,0,0,0],events=back,method='DOP853',rtol=2e-10,atol=2e-12)
    assert ans.status==1
    r,v,phi,t=ans.y[:,-1]
    assert max(abs(r-lo),abs(v),abs(t-T),abs(turns-2))<1e-5
    return dict(s=p/100,kappa=g,impact=L,inner=lo,outer=hi,turns=turns,period=T,affineTime=t,
                radiusError=r-lo,velocityError=v)
if __name__=='__main__':
    loops=[loop(p,k) for p in (23.6,23.7023,target,23.8,23.9,24)]
    write('loops',loops)
    f=read('frequencies');rings=read('rings');ret=read('returns')
    rows=[]
    for slow in f[(f.mode=='slow')&(f.aperture==16)]:
        data=f[(f.s==slow.s)&(f.kappa==slow.kappa)&(f.h==slow.h)&(f.outer==slow.outer)&(f.aperture==16)]
        times={'slow':2*np.pi/slow.omega}
        for a in rings[(rings.s==slow.s)&(rings.kappa==slow.kappa)]:times[a.kind]=a.period
        for a in loops:
            if a['s']==slow.s and a['kappa']==slow.kappa:times['twoTurns']=a['period']
        for kind,T in times.items():
            for z in data:
                turns=z.omega*T/(2*np.pi)
                rows.append(dict(s=z.s,kappa=z.kappa,h=z.h,outer=z.outer,periodType=kind,time=T,
                                 mode=z.mode,cycles=turns,errorRadians=np.angle(np.exp(1j*z.omega*T)),
                                 retained=np.exp(-z.gamma*T)))
    write('closure',rows)
    assert max(ret.distance[ret.kind=='complex'])<1e-7
    assert min(ret.distance[ret.kind=='real'])>1e-5
    a=ret[(ret.h==.005)&(ret.scale==1)]
    b=ret[(ret.h==.005)&(ret.scale==3.7)]
    print('rescaled distance discrepancy',max(abs(a.distance-b.distance)))
    print(loops[2])
