"""Diagnostics and figure from Phase 300 trajectories."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase300 import np,out,save

def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',').view(np.recarray)

s,r,c=map(read,['scan','return','checks'])
assert len(s)==157 and len(c)==10 and len(r)==2775
assert c.drift.max()<2e-8 and c.winding.max()<1e-12
assert np.max(s.early[s.offset!=0])<1e-6
rows=[]
for h,g,amp in np.unique(np.array([s.h,s.g,s.amp]).T,axis=0):
    a=s[(s.h==h)&(s.g==g)&(s.amp==amp)]
    d=np.diff(a.offset)
    density=d/(d-np.diff(a['shift']))
    additive=d/(d-np.diff(a.sumShift))
    power=(a.signal[:-1]+a.signal[1:])/2
    assert min(density)>0 and max(abs(a['shift']+a['shift'][::-1]))<1e-8
    for x,v,w,y in zip(a.offset[:-1]+d/2,density,additive,power):
        rows.append(dict(h=h,g=g,amp=amp,initial=-x,density=v,additive=w,power=y/power.mean()))
    b=a[a.offset==.5][0]
    print('scan',h,g,amp,'at .5',b,'range',np.ptp(density),'extra',max(abs(density-additive)),
          'max residual',max(a.residual),'correlation',np.corrcoef(power,density)[0,1])
save('density',rows)
for h,g in np.unique(np.array([r.h,r.g]).T,axis=0):
    a=r[(r.h==h)&(r.g==g)]
    b=a[a['mode']==2]
    assert max(abs(b.dx+a.dx[a['mode']==3]))<1e-8
    print('late sample means',b.dx[b.t>=40].mean(),b.moment[b.t>=40].mean())
    print('return',h,g,'peak, moment, early, end, odd',max(abs(b.dx)),max(abs(b.moment)),
          max(abs(b.dx[b.t<=24])),b.dx[-1],max(abs(a.dx[a['mode']==1])))
fig,ax=plt.subplots(2,2,figsize=(11,6.8),layout='constrained')
fig.suptitle('One winding on a loop   /   measured core response',fontsize=16)
a=s[(s.h==.0625)&(s.g==.05)&(s.amp==.12)]
b=r[(r.h==.0625)&(r.g==.05)&(r['mode']==2)]
d=read('density')
d=d[(d.h==.0625)&(d.g==.05)&(d.amp==.12)]
blue,red='#185c80','#b54721'
def panel(ax,x,y,z,title,label,unit,names):
    ax.plot(x,y,color=blue,lw=2.4,label=names[0])
    ax.plot(x,z,'--',color=red,lw=1.6,label=names[1])
    ax.set(title=title,xlabel=label,ylabel=unit)
    ax.legend(frameon=False,fontsize=8)
    ax.grid(alpha=.18)
    ax.spines[['top','right']].set_visible(False)
panel(ax[0,0],a.offset,a.intensity,1+a.overlap,'Two arrivals at the core','Pulse offset','Relative integrated signal',['Measured','Linear prediction'])
panel(ax[0,1],a.offset,a.peak,abs(a['shift']),'Temporary and final motion','Pulse offset','Absolute displacement',['Peak','At time 26'])
panel(ax[1,0],d.initial,1e3*(d.density-1),1e3*(d.additive-1),'Uniform ensemble at time 26','Initial core position','Density change per thousand',['Measured','Single routes added'])
panel(ax[1,1],b.t,b.dx,b.moment,'Pulse launched inside the core','Time','Short minus long loop',['Field crossing','Local winding moment'])
fig.savefig(out/'winding.png',dpi=165)
