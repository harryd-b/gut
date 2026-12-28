"""Visual comparison of model dependence and the gravity branch."""
from phase282checks import data,root
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'axes.labelcolor':'#233849','text.color':'#233849','font.size':10})
fig,ax=plt.subplots(1,3,figsize=(13,4.4),layout='constrained')
a,b,c=ax
colors=['#2360a4','#007a6c','#bf5027','#677381']
T=data('turn')
core=data('cores')
K=np.geomspace(.03,30,300)
for s,col in zip([.25,.5,.75,1.],colors):
    a.plot(K,s+(1-s)*K**2/(1+K**2),lw=2.2,color=col,label=f's = {s:g}')
    r=core[(core['outer']==80)&(core['s']==s)][0]
    b.scatter(r['alphaModel'],r['massRatio'],s=60,color=col,zorder=3)
    z=T[(T['outer']==80)&(T['s']==s)]
    if s==.25:
        c.plot(z['kappa'],z['center'],color=col,lw=2.2)
a.set(xscale='log',xlabel='Wavenumber / massive pole',ylabel='Response × wavenumber²',title='Same short-distance strength')
a.legend(frameon=False,fontsize=9,loc='lower right')
b.set(xlabel='Long-range model coefficient',ylabel='Core mass / massive pole',title='Different self-consistent masses')
z=data('twins')
z=z[z['outer']==80]
c.axvline(.19,color='#535965',ls='--',lw=1)
c.scatter(z['kappa'],z['center'],color='#bf5027',s=42,zorder=3)
for t in z:
    c.annotate(f"{t['center']:.3f}",(t['kappa'],t['center']),xytext=(-8,2),ha='right',textcoords='offset points')
c.set(xlabel='Gravity strength κ',ylabel='Central clock / clock at infinity',title='Two static branches at s = ¼',xlim=(.17,.196),ylim=(.08,.40))
for axis in ax:axis.grid(alpha=.18)
fig.savefig(root/'selection.png',dpi=150)
