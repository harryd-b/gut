"""Show total, baseline and difference at the same scale on each row."""
from phase280solve import root
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=np.genfromtxt(root/'curve.csv',delimiter=',',names=True)
fig,axes=plt.subplots(1,2,figsize=(10,4.7),layout='constrained',sharey=True)
for ax,y in zip(axes,[1,0]):
    z=a[a['y']==y]
    for k,color,title in [('zero','#81746a','Zero angle'),('total','#007972','Full at π/4'),('change','#b8401c','Difference')]:
        ax.plot(z['weight'],1000*z[k],label=title,color=color,lw=2.4,ls='--' if k=='zero' else '-')
    ax.axhline(0,color='#273742',lw=.8)
    ax.set_title(['Outer row','Centre row'][y])
    ax.set_xlabel('Blocked-link weight')
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlim(0,1)
    ax.grid(axis='y',alpha=.15)
axes[0].set_ylabel('Four-site curvature K₃  (× 10⁻³)')
axes[1].legend(frameon=False,loc='lower left')
fig.suptitle('How holding the charges changes curvature on the 5 × 3 grid',fontsize=14)
fig.savefig(root/'curvature.png',dpi=150)
