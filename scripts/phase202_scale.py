"""Compare moving filters and a free radial Dirichlet mode."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from phase201 import base
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def run(out):
    data = np.genfromtxt(out/'filters.csv',names=True,delimiter=',')
    freq = np.genfromtxt(out/'frequencies.csv',names=True,delimiter=',')
    gap = np.genfromtxt(out/'gap.csv',names=True,delimiter=',')
    root = brentq(lambda z:np.sin(z)-z*np.cos(z),np.pi,1.5*np.pi)
    radii = np.array([16,32,64,128])
    modes,rows = [],[]
    for r in radii:
        a = freq[(freq['R']==r)&(freq['h']==.1)][0]
        b = gap[(gap['R']==r)&(gap['h']==.1)][0]
        assert a['polar0']==b['minimum']
        modes.append([r,a['polar0'],root/r,a['polar0']*r/root-1])
    base.save(out,'free','R minimum free relative_difference',modes)
    fig,(left,right) = plt.subplots(1,2,figsize=(10,3.9),layout='constrained')
    for upper in [1,2,4]:
        for label,scale,color,marker in [('Unfiltered',0,'#133550','o'),
                                        ('Moving, λR = 6.4',6.4,'#ae4b21','s'),
                                        ('Moving, λR = 12.8',12.8,'#8c689e','^'),
                                        ('Fixed, λ = 0.1',-1,'#007775','D')]:
            values = []
            for r in radii:
                l = scale/r if scale>=0 else .1
                row = data[(data['R']==r)&(data['h']==.1)&(data['upper']==upper)&
                           (data['lower']==l)&np.isinf(data['width'])]
                values.append(row['hard'].item())
            change = values[-1]-values[-2]
            if scale==0:
                full = change
            rows.append([upper,label.replace('λ','lambda'),*values,change,change/full])
            if upper==2:
                left.plot(radii,values,marker=marker,color=color,label=label,lw=2)
    base.save(out,'moving','upper rule R16 R32 R64 R128 increment fraction',rows)
    left.set_title('Rotational inertia correction',loc='left',weight='bold')
    left.set_ylim(0,.6)
    left.legend(fontsize=8,frameon=False)
    left.set_ylabel('Reduced units')
    right.plot(radii,[m[1] for m in modes],color='#007775',lw=2,label='Lowest retained mode',marker='o',ms=8)
    right.plot(radii,root/radii,color='#133550',ls='--',label='Free radial mode',lw=1.5,marker='.')
    right.set_title('Lowest frequency follows the box',loc='left',weight='bold')
    right.set_ylabel('Dimensionless frequency')
    right.legend(frameon=False,fontsize=8)
    for ax in [left,right]:
        ax.set_xscale('log',base=2)
        ax.set_xticks(radii,labels=radii)
        ax.set_xlabel('Box radius in model units')
        ax.spines[['top','right']].set_visible(False)
        ax.grid(axis='y',alpha=.2)
    fig.savefig(out/'scale.png',dpi=175)


if __name__=='__main__':
    run(Path(sys.argv[1]))
