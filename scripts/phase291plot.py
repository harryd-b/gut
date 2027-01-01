"""One real null orbit and its field-phase check."""
from phase291closure import folder,read,metric,target,k,np
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
p=read('profiles');rings=read('rings');loops=read('loops');cl=read('closure')
teal,ink,red,gray='#00796d','#183b55','#ba4821','#768696'
d=p[p.mode=='slow']
a.semilogx(d.r,d.clock,color=ink,lw=2)
a.set(xlim=(.05,50),ylim=(.15,1.05),xlabel='Areal radius',ylabel='Local clock / infinity clock',title='Clock rate in the core')
z=loops[loops.s==.2375][0]
u=np.linspace(-np.pi/2+1e-5,np.pi/2-1e-5,4001)
r=(z.inner+z.outer)/2+(z.outer-z.inner)*np.sin(u)/2
q,speed,_=metric(r,target,k)
angle=cumulative_trapezoid(z.impact*q*q*(z.outer-z.inner)*np.cos(u)/(2*speed*np.sqrt(1-(q*z.impact)**2)),u,initial=0)
phi=np.r_[angle,4*np.pi-angle[::-1]]
rr=np.r_[r,r[::-1]]
for name,color in [('stable',teal),('unstable',red)]:
    w=rings[(rings.s==.2375)&(rings.kind==name)][0]
    a.scatter(w.r,w.lapse,s=40,color=color,zorder=3,label=name.capitalize()+' ring')
    b.add_patch(plt.Circle((0,0),w.r,fill=False,color=color,ls='--',lw=1.6))
b.plot(rr*np.cos(phi),rr*np.sin(phi),color=ink,lw=2)
b.scatter(z.inner,0,s=30,color=ink)
b.set(xlim=(-.71,.71),ylim=(-.71,.71),aspect='equal',title='Two turns in one radial cycle',xlabel='Equatorial projection (model units)')
a.legend(frameon=False,loc='lower right',fontsize=8)
d=cl[(cl.s==.2375)&(cl.h==.0025)&(cl.periodType=='twoTurns')]
for i,x in enumerate(d):
    c.barh(i,x.cycles,color=[teal,ink,gray,gray][i],height=.62)
    c.text(x.cycles+.03,i,f'{x.cycles:.3f}',va='center',fontsize=9)
c.set_yticks(range(4),['Slow','Fast','Upper 1','Upper 2'])
c.set(xlim=(0,3.2),xticks=[0,1,2,3],title='Field cycles during the orbit',xlabel='Cycles measured at fixed radius')
c.invert_yaxis()
for ax in [a,b,c]:
    ax.set_axisbelow(True)
    ax.grid(alpha=.18)
fig.savefig(folder/'clocks.png',dpi=145)
