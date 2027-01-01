"""Visual comparison of matched timing probes and the discrete curl control."""
from phase265 import root,read
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
x=read('modes')
x=x[(x[:,0]==24)&(x[:,1]==1)]
p=read('pullback')
p=p[(p[:,0]==24)&(p[:,2]==.5)]
fig,axes=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
teal='#087d74'
navy='#18324b'
red='#b7491e'
for a in axes:
    a.spines[['top','right']].set_visible(False)
    a.set_axisbelow(True)
    a.grid(axis='y',color='#dbe4e9')
    a.tick_params(colors=navy)
a,b=axes
a.set_title('Bounded loop on the 24? cube',loc='left',color=navy,weight='bold')
i=[0,5,3,7,8]
a.bar(range(5),x[i,6],yerr=x[i,7],capsize=3,color=[navy,red,teal,teal,teal],width=.66)
a.set_xticks(range(5),['Flat','Uniform\nRMS','1 cycle','5 cycles','7 cycles'])
a.set(ylabel='Longitudinal power per component',ylim=(0,.085))
b.set_title('Plane wave on the same tilted slices',loc='left',color=navy,weight='bold')
b.bar(range(3),p[:,3],width=.52,color=red,label='Temporal term omitted')
b.scatter(range(3),p[:,7],s=60,color=teal,label='Full spacetime curl',zorder=4)
b.set_xticks(range(3),['1 cycle','5 cycles','7 cycles'])
b.set(ylabel='RMS divergence of face flux',ylim=(-.002,.036))
b.legend(loc='upper left',frameon=False)
fig.savefig(root/'timing.png',dpi=150)
