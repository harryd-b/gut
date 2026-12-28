"""Display holdout costs, mode weights and dynamic response."""
from phase274base import root
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def table(name):
    return np.genfromtxt(root/(name+'.csv'),names=True,delimiter=',')
p=table('pairs')[:9]
a=table('modes')
b=table('frequency')
assert len(a)==16 and len(b)==144 and len(table('matrix'))==144
assert max(a['residual'])<1e-8
assert max(b['residual'])<1e-8
u=a[(a['m']==1)&(a['step']==1)&(a['g']==1)]
fig,(ax,mid,right)=plt.subplots(1,3,figsize=(13,4.25),layout='constrained')
green='#006c79';rust='#b44926';slate='#465b79'
for leg,c,s,label in [(0,green,'o','Same leg'),(1,rust,'s','Opposite leg')]:
    sub=p[p['end']%2==leg]
    ax.scatter(sub['resistance'],sub['cost'],c=c,marker=s,label=label,zorder=4)
idx=p['resistance'].argsort()
ax.plot(p['resistance'][idx],p['prediction'][idx],'--',color=slate,label='Same-leg fit')
ax.set(title='Neutral charge cost',xlabel='Graph resistance',ylabel='Quadratic stiffness')
ax.legend(frameon=False,fontsize=9)
for field,c,s,label in [('gradWeight',slate,'^','Longitudinal'),('curlWeight',green,'o','Circulation'),('Zweight',rust,'s','Orientation')]:
    mid.plot(u['L'],100*u[field],marker=s,color=c,label=label)
mid.set(title='Lowest mode at first momentum',xlabel='Cells',xticks=[3,4,5],yscale='log',ylabel='Share of probe power (%)',ylim=(.0001,150))
mid.legend(frameon=False,fontsize=9,loc='center right')
for i,c,label in [(1,green,'Circulation'),(0,slate,'Longitudinal')]:
    s=b[(b['L']==4)&(b['m']==1)&(b['i']==i)&(b['j']==2)]
    right.plot(s['omega'],abs(s['real']+1j*s['imag']),marker='o' if i else '^',color=c,label=label)
right.set(title='Orientation response · four cells',xlabel='Imaginary frequency ω',ylabel='Cross-response magnitude',xticks=[0,.5,1,2])
right.legend(frameon=False,fontsize=9,loc='center right')
for x in [ax,mid,right]:x.spines[['top','right']].set_visible(False)
fig.savefig(root/'neutral.png',dpi=140)
