"""Plot measured fields and transported densities in model units."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase299 import np,out

def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',').view(np.recarray)

w=read('waves')
p=read('paths')
d=read('density')
fig,axes=plt.subplots(1,3,figsize=(13,4.2),layout='constrained')
fig.suptitle('Self-generated wave at time 30   /   mirrors at ±9',fontsize=16)
for warp,color,label in [(0,'#13628d','Flat'),(1,'#b34716','Warped')]:
    a=w[(w.L==9)&(w.warp==warp)]
    axes[0].plot(a.z,2*a.direct*a.returned*1e15,color=color,label=label)
    s=p[(p.L==9)&(p.warp==warp)&(p.h==.05)&(p.t==30)]
    axes[1].plot(s.launch,s.phaseSpeed,'o--',color=color,label=label+' phase estimate')
    r=d[(d.L==9)&(d.warp==warp)&(d.h==.1)]
    axes[2].plot(r.initial,(r.density-1)*1e12,color=color,label=label)
axes[1].plot(s.launch,s.speed,'k.-',label='Measured (both)')
for ax,title,x,y in zip(axes,['Wave interference','Velocity test','Transport of uniform centres'],
    ['Axial coordinate','Launch speed','Initial centre'],
    ['Cross term × 10¹⁵','Final speed','Density change × 10¹²']):
    ax.set(title=title,xlabel=x,ylabel=y)
    ax.grid(alpha=.2)
    ax.legend(fontsize=8,frameon=False)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'feedback.png',dpi=160)
