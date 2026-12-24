"""Loss rates and lifetime on the same branch."""
from pathlib import Path
import sys
import csv
import numpy as np
import matplotlib.pyplot as plt


def run(out):
    a = np.genfromtxt(out/'fine.csv',names=True,delimiter=',')
    with (out/'extrema_fine.csv').open() as f:
        r = {v['criterion']:v for v in csv.DictReader(f) if float(v['offset'])==0}
    fig,ax = plt.subplots(1,2,figsize=(10.6,4.8))
    fig.subplots_adjust(top=.74,left=.08,right=.96,bottom=.17,wspace=.28)
    fig.text(.08,.89,'Suppressing one wave leaves another way to lose energy',fontsize=16,weight='bold')
    fig.text(.08,.81,'Angular order 8   /   Fixed metric during each oscillation',fontsize=11)
    x = a['kappa']
    for key,color,label in [('total','#30364b','Total'),('PEM','#b4492c','Maxwell'),('sigma','#006c75','Sigma')]:
        ax[0].semilogy(x,a[key],label=label,color=color,lw=2.3)
    ax[0].set_yticks([1e-2,1e-3,1e-4,1e-5],['0.01','0.001','0.0001','0.00001'])
    ax[0].legend(frameon=False,ncol=3,fontsize=9,loc='upper center',bbox_to_anchor=(.5,1.025))
    ax[0].set_ylim(1e-6,.18)
    ax[1].plot(x,1/a['gamma'],color='#30364b',lw=2.5)
    for key,color,label,pos in [('sigma','#006c75','Least sigma loss',(.2907,870)),
                                ('power','#30364b','Longest lifetime',(.300,2450))]:
        k = float(r[key]['kappa'])
        t = 1/float(r[key]['gamma'])
        ax[1].scatter(k,t,color=color,zorder=4)
        ax[1].annotate(label,(k,t),xytext=pos,color=color,arrowprops=dict(arrowstyle='-',color=color))
        ax[0].scatter(k,float(r[key]['sigma' if key=='sigma' else 'total']),color=color,zorder=4)
    ax[1].set_ylim(0,2650)
    for panel,title in zip(ax,['Power per stored energy (log scale)','Time for amplitude to fall to 37%']):
        panel.set_title(title,loc='left',fontsize=11)
        panel.set_xlabel('Gravitational coupling κ')
        panel.set_xlim(.29,.31)
        panel.set_xticks([.29,.295,.30,.305,.31])
        panel.grid(axis='y',color='#dce3ed')
        panel.spines[['top','right','left']].set_visible(False)
        panel.tick_params(which='both',length=0,pad=6)
    fig.savefig(out/'channels.png',dpi=140)


if __name__=='__main__':
    run(Path(sys.argv[1]))
