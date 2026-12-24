"""Finite-radius comparisons for the two extreme poles."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def plot(out):
    fig,axes = plt.subplots(1,2,figsize=(10,4.6))
    fig.subplots_adjust(top=.74,left=.075,right=.97,bottom=.17,wspace=.22)
    fig.text(.075,.89,'Similar central energy, different wave cancellation',fontsize=16,weight='bold')
    fig.text(.075,.81,'Order 8 at fixed curvature   /   Each mode has unit energy inside radius 2',fontsize=11)
    for j,color,label in [(4,'#b4492c','25 cycles'),(3,'#006c75','751 cycles')]:
        a = np.genfromtxt(out/('mode%d.csv'%j),names=True,delimiter=',')
        b = np.genfromtxt(out/('overlap%d.csv'%j),names=True,delimiter=',')
        axes[0].plot(a['x'],100*a['enclosed'],lw=2.3,color=color,label=label)
        denom = b['integrated_magnitude'][np.argmin(abs(b['x']-2))]
        axes[1].plot(b['x'],100*b['absolute']/denom,lw=2.3,color=color)
    for ax,title in zip(axes,['Energy enclosed (%)','Net sigma amplitude (% of unsigned sum)']):
        ax.set_title(title,fontsize=11,loc='left')
        ax.set_xlabel('Radius in model units')
        ax.grid(axis='y',color='#dce3ed')
        ax.spines[['top','right','left']].set_visible(False)
        ax.tick_params(length=0,pad=5)
        ax.set_xlim(.2,2)
    axes[0].axvline(.6,color='gray',ls=':',lw=1)
    axes[0].set_ylim(0,105)
    axes[0].legend(loc='lower right',frameon=False)
    axes[1].set_ylim(0,60)
    for y,c in [(44.8,'#b4492c'),(9.4,'#006c75')]:
        axes[1].text(1.95,y+2,f'{y}%',ha='right',color=c,weight='bold')
    fig.savefig(out/'escape.png',dpi=145)


if __name__=='__main__':
    plot(Path(sys.argv[1]))
