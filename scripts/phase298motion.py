"""Classical two-centre trajectories, action and two-branch transport."""
from phase298 import *
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
from phase282core import assess

def profile(label,h):
    r=read(label)
    r=r[r.h==h]
    return {key:CubicSpline(r.d,r[key],extrapolate=False) for key in ['energy','relative','CC','dipole','dDipole','virial']}

def moving(label,h,v,vc):
    f=profile(label,h)
    U,M,A=[f[x] for x in ('energy','relative','CC')]
    P=A(8)*vc
    def rhs(t,y):
        c,d,p,S=y
        u=P/A(d);w=p/M(d)
        return [u,w,.5*(u*u*A(d,1)+w*w*M(d,1))-U(d,1),.5*(P*u+p*w)-U(d)]
    t=np.linspace(0,30,301)
    sol=solve_ivp(rhs,(0,30),[0,8,v*M(8),0],t_eval=t,rtol=1e-11,atol=1e-13,max_step=.05,method='DOP853')
    assert sol.success
    c,d,p,S=sol.y
    vel=P/A(d);rate=p/M(d)
    energy=.5*(P*vel+p*rate)+U(d)
    err=max(abs(energy/energy[0]-1))
    speed=max(abs(vel)+abs(rate)/2)
    assert err<1e-8 and speed<.2 and min(d)>3 and max(d)<10
    q=dict(label=label,h=h,initialD=v,initialC=vc)
    rows=[dict(**q,t=t[i],C=c[i],d=d[i],left=c[i]-d[i]/2,right=c[i]+d[i]/2,
               dDot=rate[i],Cdot=vel[i],momentum=P,relativeP=p[i],energy=energy[i],action=S[i]) for i in range(len(t))]
    return rows,dict(**q,end=d[-1],endC=c[-1],finalD=rate[-1],speed=speed,drift=err,action=S[-1])

def paths():
    rows=[];summary=[];comparison=[]
    for label,hs in [('projection',[.05,.025]),('relaxed',[.04,.02])]:
        r=read(label)
        for h in hs:
            for v,vc in [(0,0),(.04,0),(-.04,0),(0,.04),(0,-.04)]:
                data,meta=moving(label,h,v,vc)
                rows.extend(data);summary.append(meta)
        f=profile(label,hs[-1])
        for h in hs+[.0125]:
            a=r[r.h==h]
            for d in (4,6,8):
                R=np.hypot(d,2.)
                diff=lambda key:float(a[key][np.isclose(a.d,R)][0]-a[key][a.d==d][0])
                point=lambda x:(share+(1-share)*np.exp(-x))/(4*np.pi*x)
                size=float(f['virial'](d)-d*f['energy'](d,1))
                comparison.append(dict(label=label,h=h,d=d,total=diff('energy'),sigma=diff('sigma'),
                     em=diff('em'),heavy=diff('heavy'),point=point(d)-point(R),phase=1e4*diff('energy'),
                     sizeAtMedium=size,sizeFraction=size/f['energy'](d)))
    save('motion',rows);save('trajectories',summary);save('held',comparison)
    for r in summary:
        if r['initialD']==0 and r['initialC']>=0:print(r)
    for r in comparison:
        if r['d']==8:print(r)
    return rows

def fringe(rows):
    a=[z for z in rows if z['label']=='relaxed' and z['h']==.02 and z['initialC']==.04]
    b=[z for z in rows if z['label']=='relaxed' and z['h']==.02 and z['initialC']==-.04]
    assert max(abs(x['d']-y['d'])+abs(x['action']-y['action']) for x,y in zip(a,b))<1e-10
    P=a[0]['momentum'];v=a[-1]['Cdot']
    # Plane HJ sheets, translation-invariant initial density over one fringe.
    phase=2*np.pi*(np.arange(512)+.5)/512
    data=[]
    for ratio in [0,.5,1.]:
        u=np.exp(.5j*phase);wave=u+ratio*u.conj()
        intensity=abs(wave)**2/(1+ratio**2)
        guide=v*np.real((u-ratio*u.conj())/wave)
        uniform=np.zeros(512)
        for sign,w in [(1,1.),(-1,ratio**2)]:
            # Evolve all centres by the actual collective trajectory displacement.
            ix=np.floor(((phase+2*P*sign*a[-1]['C'])%(2*np.pi))*512/(2*np.pi)).astype(int)
            uniform+=np.bincount(ix,minlength=512)*w/(1+ratio**2)
        assert np.max(abs(uniform-1))<1e-12
        if ratio==0:assert max(abs(guide-v))<1e-12
        if ratio==1:assert max(abs(guide))<1e-12
        data.extend(dict(ratio=ratio,phase=x,C=x/(2*P),classical=y,coherent=z,guide=g,positive=v,negative=-v)
                    for x,y,z,g in zip(phase,uniform,intensity,guide))
    save('fringes',data)
    print('period',np.pi/P,'v',v)

if __name__=='__main__':
    single=assess(equilibrium(),share,5e-5,80)[0]
    print('isolated',single['massRatio'],single['half'])
    save('isolated',[single])
    fringe(paths())
