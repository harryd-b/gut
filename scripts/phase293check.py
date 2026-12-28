"""Separate changes near fixed clock phase from gains at arbitrary endpoints."""
from phase293metrics import out,save,np,read,radii
from functools import lru_cache
from scipy.interpolate import CubicSpline
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
s=load('summary')
y=load('series')
assert len(s)==108 and len(y)==68*1001
print('maxerrors',max(s.error),max(s.angularError),'overlap',min(s.minOverlap),'minSpin',min(s.finalSpin))
assert min(s.finalSpin)>0 and max(s.error)<1e-8 and max(s.angularError)<1e-8
rows=[]
@lru_cache(None)
def clocks(i,z,a):
    diff=read(80,i,z,a)-read(80,0,0,0)
    return CubicSpline(radii(80),diff[::2,:,0],axis=1)([.36,.483122,.60])
alternate=[]
for i in range(0,len(y),1001):
    a=y[i:i+1001]
    if a.amp[0]==0:
        ref=s[(s.ell==a.ell[0])&(s.amp==0)][0]
        print('static',ref.ell,ref.gamma/ref.refGamma-1,ref.finalFlux)
        assert abs(ref.gamma/ref.refGamma-1)<.01
        assert max(abs(a.energy-np.exp(-2*ref.gamma*a.t)))<1e-8
        continue
    if a.ell[0]==64:
        ci=['slow','fast','upper1','upper2'].index(a.seed[0])
        for R,clock in zip([.36,.483122,.60],clocks(ci,a.onlyZ[0],a.amp[0]).T):
            for direction in [-1,1]:
                f=direction*clock
                ii=np.where((f[:-1]<0)&(f[1:]>=0))[0]
                times=a.t[ii]-.1*f[ii]/(f[ii+1]-f[ii])
                for t0,t1 in zip(times,times[1:]):
                    if t1-t0<3:continue
                    rec=dict(seed=a.seed[0],onlyZ=a.onlyZ[0],amp=a.amp[0],radius=R,direction=direction,start=t0,end=t1)
                    for field in ['energy','spin','work','flux']:
                        rec[field]=np.diff(np.interp([t0,t1],a.t,a[field]))[0]
                    alternate.append(rec)
    idx=np.where((a.clock[:-1]<0)&(a.clock[1:]>=0))[0]
    t=a.t[idx]-.1*a.clock[idx]/(a.clock[idx+1]-a.clock[idx])
    if len(t)<2:continue
    for start,end in zip(t,t[1:]):
        if end-start<3:continue
        row=dict(ell=a.ell[0],seed=a.seed[0],onlyZ=a.onlyZ[0],amp=a.amp[0],start=start,end=end)
        for key in ['work','flux','energy','spin','phase']:
            row[key]=np.diff(np.interp([start,end],a.t,a[key]))[0]
        rows.append(row)
save('cycles',rows)
save('clocks',alternate)
alt=load('clocks')
for R in np.unique(alt.radius):
    z=alt[alt.radius==R]
    print('clock',R,len(z),sum(z.energy>0),max(z.energy),min(z.spin))
v=load('cycles')
b=s[(abs(s.amp)==.0001)&(s.n==80)&(s.h==.0125)&(s.dt==.005)&(s.R==6)]
for l in (16,32,48,64):
    m=b[b.ell==l]
    c=v[v.ell==l]
    print(l,'W',min(m.finalWork),max(m.finalWork),'leak',min(m.finalFlux),max(m.finalFlux),
          'spin',min(m.finalSpin),max(m.finalSpin),'gain',sum(m.finalWork>m.finalFlux),
          'late',sum(m.lateWork>m.lateFlux),'cycles',len(c),sum(c.energy>0),sum(c.spin<=0),
          'phase',max(abs(m.phase)))
    print('both halves',sum((m.lateWork>m.lateFlux)&(m.finalWork-m.lateWork>m.finalFlux-m.lateFlux)))
    assert np.all(m.amp[::2]==-m.amp[1::2])
    print('paired maximum energy change',np.max((m.finalWork-m.finalFlux).reshape(-1,2).mean(axis=1)))
for key,mask in [('n',s.n==120),('amp',abs(s.amp)==.00005),('h',s.h==.00625),('dt',s.dt==.0025),('R',s.R==10)]:
    changes=[]
    for z in s[mask]:
        a=b[(b.ell==z.ell)&(b.seed==z.seed)&(b.onlyZ==z.onlyZ)&(b.amp*z.amp>0)][0]
        changes.append([z.finalWork*abs(a.amp/z.amp)-a.finalWork,z.finalFlux/a.finalFlux-1,z.finalSpin/a.finalSpin-1])
    print(key,np.max(np.abs(changes),axis=0))
fig,ax=plt.subplots(1,3,figsize=(13,4.5),layout='constrained')
navy='#183453';teal='#087d75';rust='#be5429'
for q in ax:
    q.spines[['top','right']].set_visible(False)
    q.grid(alpha=.21)
    q.set_xlabel('Model time')
for l in (16,32,48,64):
    z=y[(y.ell==l)&(y.seed=='static')]
    ax[0].semilogy(z.t[1:],z.flux[1:],label=f'ℓ = {l}')
ax[0].set(title='Unperturbed energy loss',ylabel='Fraction radiated')
ax[0].legend(frameon=False,ncol=2)
for sign,c in [(1,teal),(-1,rust)]:
    z=y[(y.ell==64)&(y.seed=='slow')&(y.onlyZ==0)&(y.amp*sign>0)]
    ax[1].plot(z.t,1e6*(z.energy-1),color=c,label='Positive seed' if sign==1 else 'Negative seed')
    ax[2].plot(z.t,1e6*z.spin,color=c,lw=2 if sign==1 else 1.5,ls='-' if sign==1 else '--',label='Positive seed' if sign==1 else 'Negative seed')
ax[1].set(title='Wave energy can rise or fall',ylabel='Change (ppm)')
ax[2].set(title='Both signs lose angular momentum',ylabel='Net outward fraction (ppm)')
ax[1].set_ylim(-115,145)
ax[1].legend(frameon=False,fontsize=8,ncol=2,loc='upper center')
ax[2].legend(frameon=False,fontsize=9)
fig.suptitle('Phase 293    |    Leakage and response to the slow radial mode at ℓ = 64',color=navy,weight='bold',fontsize=15)
fig.savefig(out/'maintenance.png',dpi=145)
