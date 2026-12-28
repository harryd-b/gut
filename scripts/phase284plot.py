"""Branch stability and screened response."""
from phase284base import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(12,4),layout='constrained')
t=read('fold');u=read('branches');f=read('far');v=read('radial')
teal='#00786f';red='#b74221';ink='#23394e'
a.plot(t['kappa'],t['lapse'],color=ink)
a.axvline(.19,color='#b5bcc1',ls='--')
a.set(xlabel='Gravity strength κ',ylabel='Central clock / infinity clock',title='Two roots at κ = 0.19',xlim=(.189,.193),ylim=(.146,.265))
a.ticklabel_format(axis='x',useOffset=False)
b.plot(t['lapse'],t['fine'],color=ink)
b.axhline(0,color='#87929e',lw=1)
b.axvline(.20113,color='#b5bcc1',ls='--')
b.set(xlabel='Central clock / infinity clock',ylabel='Lowest radial energy curvature',title='Where stability changes')
for name,col in [('A',teal),('B',red)]:
    z=u[u['branch']==name][0]
    h=v[(v['branch']==name)&(v['live']==1)][-1]
    for ax,x,y in [(a,.19,z['center']),(b,z['center'],h['low'])]:
        ax.scatter(x,y,color=col,s=58,zorder=4)
        ax.annotate(name,(x,y),xytext=(-14,1),textcoords='offset points',weight='bold',color=col)
    p=f[f['branch']==name]
    c.plot(p['r'],p['inferred'],color=col,marker='o',ms=4,label='Branch '+name)
c.axhline(.25,color=ink,ls='--',lw=1)
c.set(xlabel='Areal radius (model units)',ylabel='Scaled potential',title='Same long-range coefficient',xscale='log')
c.legend(frameon=False)
for ax in [a,b,c]:ax.grid(alpha=.15)
fig.savefig(root/'branches.png',dpi=145)
