"""Independent warped propagation, current and detector checks."""
from phase298 import *
from phase298motion import profile
from phase291seed import fields,background,k,target
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import CubicSpline
from itertools import product
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def warp():
    # Phase 292 Maxwell probe on the spherical equilibrium. Both basis waves
    # are fixed by local initial data, with no global outgoing pole assumed.
    r=np.linspace(.483122,8,4001)
    *_,N,A,_=fields(background(target,k),np.log(r))
    clock=A*np.sqrt(N)
    b=A*N
    x=cumulative_simpson(1/b,x=r,initial=0)
    V=6*clock**2/r**2
    potential=CubicSpline(x,V)
    rows=[]
    for w in [2.,4.]:
        k0=np.sqrt(w*w-V[0])
        def rhs(z,u):return [u[1],(potential(z)-w*w)*u[0]]
        sol=solve_ivp(rhs,[0,x[-1]],[1+0j,1j*k0],method='DOP853',t_eval=x,rtol=1e-11,atol=1e-13)
        assert sol.success
        u,p=sol.y
        for a in [0,.5,1.]:
            wave=u+a*u.conj()
            dx=p+a*p.conj()
            j=(wave.conj()*dx).imag
            err=max(abs(j-k0*(1-a*a)))
            assert err<1e-8
            intensity=abs(wave)**2/(abs(u)**2*(1+a*a))
            assert max(abs((w/clock)*clock-w))<1e-12
            for i in range(0,len(r),4):
                rows.append(dict(w=w,ratio=a,r=r[i],clock=clock[i],local=w/clock[i],optical=x[i],
                                 basisPhase=np.angle(u[i]),
                                 fringe=intensity[i],current=j[i],error=err))
        print('wave',w,x[-1],np.unwrap(np.angle(u))[-1],w/clock[0],w/clock[-1])
    save('waves',rows)

def audit():
    moments=[]
    for model in [frame,relaxed]:
        r,_,w,mu,wt,x,_,_=mesh(.02,1,208)
        for d in (4,6,8):
            c=1.25
            z=x[...,2]+c
            dv=2*np.pi*(w*r*r)[:,None]*wt
            A,_=tangents(x,d,model)
            q=charge(A)
            dip=-np.sum(z*q*dv)
            obs=-np.sum(z*z*q*dv)/(2*dip)
            inferred=profile('relaxed' if model==relaxed else 'projection',.02 if model==relaxed else .025)
            from scipy.optimize import brentq
            est=brentq(lambda a:inferred['dipole'](a)-dip,3,10)
            assert abs(obs-c)<1e-8 and abs(est-d)<1e-5
            moments.append(dict(model=model.__name__,c=c,d=d,observedC=obs,observedD=est,dipole=dip))
    save('moments',moments)
    for label in ('projection','relaxed'):
        a=read(label)
        print(label,'net, continuity, cross, min inertia, d derivative',max(abs(a.net)),max(a.continuity),max(abs(a.CD)),min(a.relative),min(a.dDipole))
        assert max(abs(a.net))<1e-8 and max(a.continuity)<3e-5 and min(a.dDipole)>0
    traj=read('trajectories')
    print('max speed/drift',max(traj.speed),max(traj.drift))
    # Continuity of the full 3D pullback, checked away from the integration mesh.
    x=np.random.default_rng(42).normal(size=(200,3));x[:,2]+=4
    rows=[]
    for model in [frame,relaxed]:
        def current(x,d):
            A,V=tangents(x,d,model)
            return np.stack([np.sum(V*np.cross(A[...,(i+1)%3,:],A[...,(i+2)%3,:]),axis=-1)/(2*np.pi**2) for i in range(3)],axis=-1)
        for h in [.001,.0005,.00025]:
            q=(charge(tangents(x,8+h,model)[0])-charge(tangents(x,8-h,model)[0]))/(2*h)
            div=sum((current(x+h*z,8)-current(x-h*z,8))[:,i]/(2*h) for i,z in enumerate(np.eye(3)))
            rows.append(dict(model=model.__name__,h=h,relative=np.linalg.norm(div+q)/np.linalg.norm(q)))
        assert rows[-1]['relative']<1e-4
    save('continuity',rows)
    # All local deterministic tables, then an independent uniform random setting on each side.
    local=[]
    for a,b,c,d in product([1.,-1.],repeat=4):
        S=a*c+a*d+b*c-b*d
        local.append(dict(a0=a,a1=b,b0=c,b1=d,CHSH=S))
    assert max(abs(r['CHSH']) for r in local)==2
    save('classical',local)
    # Laboratory projection of the two opposite translation modes. No postselection.
    phase=read('fringes')
    table=[]
    for a in [0,.5,1.]:
        z=phase[phase.ratio==a]
        def contrast(u):return (max(u)-min(u))/(max(u)+min(u))
        table.append(dict(ratio=a,observed=contrast(z.classical),target=contrast(z.coherent),
                          meanVelocity=np.mean(z.guide*z.coherent),plus=z.positive[0],
                          meanErrorPlus=np.mean(abs(z.guide-z.positive)),rmsIntensity=np.mean((z.coherent-z.classical)**2)**.5))
    save('comparison',table)
    print(table)

def plot():
    motion=read('motion');fr=read('fringes');wave=read('waves')
    fig,ax=plt.subplots(1,3,figsize=(14,4.7),layout='constrained')
    navy='#173858';teal='#087d75';rust='#be5429'
    for q in ax:
        q.spines[['top','right']].set_visible(False)
        q.grid(alpha=.18)
        q.set_axisbelow(True)
    for v,color in [(-.04,rust),(0,navy),(.04,teal)]:
        a=motion[(motion.label=='relaxed')&(motion.h==.02)&(motion.initialD==v)&(motion.initialC==0)]
        ax[0].plot(a.t,a.d,label=f'Initial rate {v:+.2f}',color=color)
    ax[0].set(title='Unforced separation',xlabel='Model time',ylabel='Core separation')
    ax[0].legend(frameon=False,fontsize=9)
    z=wave[(wave.w==2)&(wave.ratio==1)]
    ax[1].plot(z.r,z.fringe,color=navy)
    ax[1].plot(z.r,z.local/z.w,color=rust)
    ax[1].set(title='Waves on the warped geometry',xlabel='Model radius',ylabel='Dimensionless ratio')
    ax[1].legend(['Standing intensity / baseline','Local / distant frequency'],frameon=False,fontsize=8)
    a=fr[fr.ratio==1]
    ax[2].plot(a.phase/np.pi,a.coherent,color=teal,lw=2.5)
    ax[2].plot(a.phase/np.pi,a.classical,color=rust,ls='--',lw=2.5)
    ax[2].set(xlabel='Relative action phase / π',ylabel='Relative density',title='Opposite translation branches',ylim=(-.08,2.52))
    ax[2].legend(['Coherent phase prediction','Transported centres'],frameon=False,fontsize=9)
    fig.suptitle('Phase 298    |    Classical field interference and collective motion',color=navy,weight='bold',fontsize=15)
    fig.savefig(out/'guidance.png',dpi=145)
if __name__=='__main__':
    warp();audit();plot()
