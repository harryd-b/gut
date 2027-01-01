"""Compare the single-coordinate approximation with release into radial waves."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
t,y = np.loadtxt(out/'trace.csv',delimiter=',',skiprows=1).T
peak = np.loadtxt(out/'release.csv',delimiter=',',skiprows=1)[-1,3:]
fig,(a,b) = plt.subplots(1,2,figsize=(10,3.6),width_ratios=[1.7,1],layout='constrained')
teal,navy = '#007674','#24385b'
a.plot(t,np.cos(2*np.pi*t),'--',color=navy,label='Single size coordinate',lw=1.4)
a.plot(t,y,color=teal,label='Open radial field',lw=2.6)
a.set(xlim=(0,5),ylim=(-1.12,1.12),xlabel='Time in trial periods',ylabel='Core dilation relative to release')
a.legend(loc='upper center',ncol=2,frameon=False,fontsize=9,bbox_to_anchor=(.5,1.16))
b.semilogy(range(1,6),peak,'o-',color=teal,lw=2)
for i,v in enumerate(peak):
    b.text(i+1+(0 if i==0 else .12),v*2.3,f'{v*100:.3g}%',ha='center',color=navy)
b.set(xticks=range(1,6),xlim=(.45,5.85),ylim=(5e-6,7),xlabel='Trial period number')
b.set_title('Peak absolute core dilation',color=navy,pad=10)
for ax in (a,b):
    ax.grid(axis='y',alpha=.22)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'release.png',dpi=170)
