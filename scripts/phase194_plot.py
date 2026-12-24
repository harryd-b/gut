"""Effect of correlated readout and recoil in the rotating pair."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
fig,(a,b) = plt.subplots(1,2,figsize=(9.8,4.2),layout='constrained',sharey=True)
meters = ['plain','matched','cross']
colors = ['#163653','#007b72','#bc4b1e']
x = np.arange(3)
for ax,file in [(a,'sample'),(b,'contrast')]:
    data = np.genfromtxt(out/(file+'.csv'),names=True,dtype=None,encoding='utf8',delimiter=',')
    data = data[data['state']=='rotation']
    for i,m in enumerate(meters):
        row = data[data['meter']==m]
        if file=='sample':
            ax.plot([i,i],row['slope'],color=colors[i],alpha=.4,lw=2)
            for r in row:
                ax.errorbar(i,r['slope'],yerr=2*r['se'],fmt='o' if r['sign']==1 else 's',
                            color=colors[i],capsize=4,label=('Positive' if r['sign']==1 else 'Negative') if i==0 else None)
        else:
            ax.errorbar(i,row['odd'][0],yerr=2*row['se'][0],fmt='o',color=colors[i],capsize=4)
    ax.axhline(0,color='#777777',lw=.7)
    ax.set_xticks(x,['Independent','Matched noise','Correlated'])
    ax.set_xlim(-.45,2.45)
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.14)
a.set(title='Raw slopes by rotation sign',ylabel='Inferred rotation per modular unit')
a.legend(frameon=False,loc='upper left')
b.set_title('Half the difference after reversal')
b.axhline(data['limit'][0],ls='--',color='#555555',label='Zero-delay symmetric rate')
b.legend(frameon=False,loc='upper left')
fig.supxlabel('Synthetic records   /   One million per sign and meter   /   Bars show ±2 standard errors',fontsize=9)
fig.savefig(out/'reversal.png',dpi=150)
