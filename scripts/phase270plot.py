"""Validate solver diagnostics and show two finite directional tests."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from phase270base import root

def read(name):
    return np.genfromtxt(root/(name+'.csv'), delimiter=',', names=True)

for name in ['cube','low','orientations','sectors','ladder','gibbs','rung','square']:
    a=read(name)
    for field in ('residual','error','pureError','stationarity'):
        if field in a.dtype.names:
            value=np.max(abs(a[field]))
            print(name,field,value)
            assert value < 1e-8

ring=read('dispersion')
pairs=read('orientations')
fig,(left,right)=plt.subplots(1,2,figsize=(10,4.35),layout='constrained')
colors=['#006c79','#ba4723']
for m,c in zip([1,-1],colors):
    a=ring[(ring['step']==1)&(ring['m']==m)]
    assert len(a)==4
    left.plot(abs(a['k']),a['gap'],'o-',label=f'm = {m:+d}',color=c)
zero=ring[(ring['step']==1)&(ring['m']==0)&(ring['L']==12)]
left.scatter(0,zero['gap'],marker='D',color='#283447',label='m = 0, L = 12')
left.set(title='Ring at θ = π/4',xlabel='Momentum magnitude  |2 sin(πm/L)|',
         ylabel='Excitation energy',ylim=(0,1.25))
left.legend(frameon=False,loc='upper left')
b=pairs[pairs['step']==2]
assert np.prod(b['relative'][b['d']==3])<0
right.axhline(0,color='#687382',lw=1)
for row in b:
    x,y=row['d'],1000*row['relative']
    right.scatter(x,y,color=colors[int(y>0)],s=50)
    right.annotate(f"p = {int(row['axisProjection'])}",(x,y),xytext=(8,0),
                   textcoords='offset points',va='center')
right.set(title='Cube at θ = π/2',xlabel='Graph distance  d',xticks=[1,2,3],
          xlim=(.75,3.55),ylim=(-8,3.5),ylabel='1,000 × (pair energy − vacuum energy)')
for ax in [left,right]:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.2)
fig.savefig(root/'coherence.png',dpi=155)
