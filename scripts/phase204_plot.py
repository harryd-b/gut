"""Charge-centre motion versus point mechanics at equal small impulse."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
data = np.genfromtxt(out/'motion.csv',names=True,delimiter=',')
rest = np.genfromtxt(out/'mass.csv',names=True,delimiter=',')[-1]['rest']
fig,axes = plt.subplots(1,2,figsize=(10,3.95),layout='constrained',sharey=True)
for ax,d in zip(axes,[1,6]):
    s = data[(data['duration']==d)&(data['sign']==1)]
    t = s['time']
    ax.axvspan(0,d,color='#e7eef5')
    ax.plot(t,s['velocity'],lw=2.6,color='#00746c',label='Charge centre')
    ax.plot(t,s['impulse']/rest,'--',lw=1.8,color='#b54920',label='Impulse / rest mass')
    ax.set_title(('Short pulse' if d==1 else 'Long pulse')+'  ·  duration '+str(d),loc='left',
                 weight='bold',color='#143553')
    ax.set(xlim=(0,10),ylim=(-.02,.7),xlabel='Time in model units')
    ax.grid(axis='y',alpha=.18)
    ax.spines[['right','top']].set_visible(False)
    ax.legend(loc='lower right',frameon=False,fontsize=9)
axes[0].set_ylabel('Velocity per unit drive impulse')
fig.savefig(out/'pulses.png',dpi=180)
