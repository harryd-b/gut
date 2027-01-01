"""Spectral location, graph eigenvalues and local timing."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase275base import root,read
import numpy as np

fig,(left,mid,right)=plt.subplots(1,3,figsize=(13,4.3),layout='constrained')
green,rust,slate='#006c79','#b54a26','#4d5977'
s=read('spectra')
for f,name,color in [(0,'Longitudinal',green),(1,'Circulation',rust),(2,'Orientation',slate)]:
    a=s[(s['L']==5)&(s['m']==1)&(s['field']==f)]
    left.plot(a['energy'],a['density'],color=color,label=name)
left.set(xlim=(.4,3.7),xlabel='Excitation energy',ylabel='Normalised power density',title='Five cells · first momentum')
left.legend(frameon=False,fontsize=8,loc='upper right')
c=read('comparison')
x=c['lambda'].argsort()
mid.plot(c['lambda'][x],c['affine'][x],'--',color=slate,label='Fit to 3 and 4 cells')
for i,label,color in [(0,'Together',rust),(1,'Opposite',green)]:
    for n in [0,1]:
        a=c[(c['legOdd']==i)&((c['L']==5)==n)]
        mid.scatter(a['lambda'],a['mean'],edgecolor=color,facecolor=color if n else 'white',s=44,
                    label=label if n else None,zorder=4)
mid.set(xlabel='Graph Laplacian eigenvalue λ',ylabel='Mean longitudinal energy',title='Longitudinal waves')
mid.legend(frameon=False,fontsize=8)
r=read('clocks')
for f,name,color in [(0,'Longitudinal',green),(1,'Circulation',rust)]:
    a=r[(r['cutoff']==1e-12)&(r['field']==f)&(r['keepCharge']==1)]
    for col,style in [('Hrate','o-'),('Krate','s--')]:
        right.plot(a['cell'][4:],a[col][4:]/a[col][0],style,color=color,
                   label=name+' · '+('H' if col=='Hrate' else 'modular'))
right.set(xlabel='Cell index',xticks=range(4),ylabel='Rate / uniform reference',title='Imposed rate variation',ylim=(.53,1.62))
right.legend(frameon=False,fontsize=8,ncol=2,loc='upper center',columnspacing=.6,handlelength=1.3)
for ax in [left,mid,right]:
    ax.spines[['right','top']].set_visible(False)
fig.savefig(root/'longitudinal.png',dpi=140)
