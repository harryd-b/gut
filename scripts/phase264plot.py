"""Diagnostic plots from the saved measurements."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase264 import root,read
import numpy as np
x=read('modes')
x=x[(x[:,1]==0)&(x[:,2]==0)&(x[:,3]==1)]
s=read('scattering')
fig,axes=plt.subplots(1,2,figsize=(11,4.1),layout='constrained')
navy='#18324b'
teal='#007d76'
orange='#bd4c23'
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#dbe4e9')
    ax.tick_params(colors=navy)
    ax.set_axisbelow(True)
a,b=axes
a.set_title('The loop has longitudinal power',loc='left',color=navy,weight='bold',pad=14)
for j,color,label in [(11,teal,'Transverse'),(13,orange,'Longitudinal')]:
    a.errorbar(x[:,4],x[:,j],yerr=x[:,j+1],fmt='o-',color=color,label=label,capsize=3)
a.set(xlim=(0,1.05),ylim=(0,.085),xlabel='First lattice momentum',ylabel='Power per component')
a.legend(frameon=False,loc='upper left')
b.set_title('Radial scattering shows a broad delay',loc='left',color=navy,weight='bold',pad=14)
b.plot(s[:,0],s[:,2],color=teal,lw=2)
b.scatter([1.4],[1.6263],color=orange,zorder=3)
b.annotate('Peak near 1.40',xy=(1.4,1.626),xytext=(2.3,1.5),color=orange,arrowprops=dict(arrowstyle='-',color=orange))
b.set(xlabel='Angular frequency in core units',ylabel='Delay in core time units',xlim=(0,8),ylim=(-.55,1.85))
fig.savefig(root/'diagnostics.png',dpi=155)
