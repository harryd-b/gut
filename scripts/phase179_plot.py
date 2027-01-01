from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def run(out):
    fig,axes = plt.subplots(1,2,figsize=(10,4.6))
    fig.subplots_adjust(top=.74,left=.08,right=.97,bottom=.17,wspace=.22)
    fig.text(.08,.89,'Which shape lasts longer?',fontsize=17,weight='bold')
    fig.text(.08,.81,'Static curved backgrounds   /   Each vertical slice compares modes on the same clock',fontsize=11)
    colors = ['#136862','#4563aa','#b13b16']
    for j,color in zip([2,5,8],colors):
        a = np.genfromtxt(out/('order%d.csv'%j),names=True,delimiter=',')
        for ax,y in zip(axes,[1/a['gamma'],a['cycles']]):
            ax.semilogy(a['kappa'],y,label='Order '+str(j),lw=2.3,color=color)
    for ax,title in zip(axes,['Time for amplitude to fall to 37%','Cycles over the same decay interval']):
        ax.set_title(title,fontsize=11,loc='left')
        ax.set_xlabel('Gravitational coupling κ')
        ax.grid(axis='y',color='#dce3ed')
        ax.spines[['top','right','left']].set_visible(False)
        ax.tick_params(which='both',length=0,pad=5)
        ax.set_xticks([0,.1,.2,.25,.3])
        ax.set_xlim(0,.305)
        ax.set_yticks([1,10,100,1000],['1','10','100','1000'])
    axes[0].legend(loc='upper left',frameon=False)
    axes[0].set_ylabel('Model time units')
    fig.savefig(out/'clocks.png',dpi=145)


if __name__=='__main__':
    run(Path(sys.argv[1]))
