"""Duration dependence at fixed spectral bandwidth."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
def load(name):
    d = np.genfromtxt(out/(name+'.csv'),names=True,dtype=None,delimiter=',',encoding='utf8')
    return d[d['upper']==2]
fig,(a,b) = plt.subplots(1,2,figsize=(10,3.9),layout='constrained')
navy,teal,rust = '#183957','#00776a','#ad4a21'
data = load('time')
for r,col in [(128,navy),(64,teal),(32,rust),(16,'#715e99')]:
    s = data[(data['R']==r)&(data['h']==.1)&(data['window']=='box')]
    a.plot(s['duration'],s['inertia'],'o-',color=col,ms=4,lw=2)
    a.text(76,s['inertia'][-1],f'R = {r}',va='center',color=col,fontsize=9)
a.set_title('The curves stay separated',weight='bold',loc='left')
a.set_ylabel('Inertia correction in reduced units')
a.set(xlim=(.21,330),ylim=(.16,.6))
data = load('stability')
for label,desc,col in [('box','Rectangular',navy),('exp','Exponential',teal)]:
    d = data[data['window']==label]
    b.plot(d['T128'],100*d['retained'],'o-',label=desc,color=col,ms=4,lw=2)
b.set_ylabel('Share of static increase (%)')
b.set_title('Radius doubling from 64 to 128',weight='bold',loc='left')
b.set(xlim=(.21,75),ylim=(0,107))
b.legend(frameon=False,loc='lower right')
for ax in (a,b):
    ax.set_xscale('log',base=2)
    ax.set_xticks([.25,1,4,16,64],labels=['0.25','1','4','16','64'])
    ax.set_xlabel('Observation time in model units')
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.25)
fig.savefig(out/'duration.png',dpi=175)
