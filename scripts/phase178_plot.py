"""Compare damping per oscillation and on the shared clock."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def plot(out):
    a = np.genfromtxt(out/'track.csv',delimiter=',',names=True)
    a = a[np.isfinite(a['omega'])]
    fig,axes = plt.subplots(1,2,figsize=(10,4.3))
    fig.subplots_adjust(top=.76,left=.08,right=.97,bottom=.16,wspace=.28)
    fig.text(.08,.89,'Higher angular orders lose amplitude faster',fontsize=17,weight='bold')
    for ax in axes:
        ax.spines[['top','right','left']].set_visible(False)
        ax.grid(axis='y',color='#dee5ec')
        ax.set_axisbelow(True)
        ax.tick_params(length=0,pad=6)
    ax = axes[0]
    ax.bar(a['j'],100*a['retention'],width=.65,color='#167779')
    for x,y in zip(a['j'],100*a['retention']):
        ax.text(x,y+1,f'{y:.1f}%',ha='center',fontsize=9)
    ax.set(xticks=a['j'],ylim=(0,56),xlabel='Angular order')
    ax.set_title('Amplitude remaining after one cycle',loc='left',fontsize=11)
    ax = axes[1]
    t = np.linspace(0,3,250)
    for i,color in [(0,'#167779'),(2,'#3861a1'),(6,'#b34027')]:
        ax.plot(t,np.exp(-a['gamma'][i]*t),color=color,lw=2.4,label=f"Order {int(a['j'][i])}")
    ax.set(xlim=(0,3),ylim=(0,1.05),xlabel='Time in model units')
    ax.set_title('Amplitude envelope on the same clock',loc='left',fontsize=11)
    ax.legend(frameon=False)
    fig.savefig(out/'persistence.png',dpi=160)


if __name__=='__main__':
    plot(Path(sys.argv[1]))
