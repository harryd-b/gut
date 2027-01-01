"""Plot actual radial solve, not the trial family."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

base = Path(sys.argv[1])
read = lambda name: np.genfromtxt(base/(name+'.csv'),delimiter=',',names=True)
profile = read('profile')
result = read('radial')[-1]
fig,(ax,bx) = plt.subplots(1,2,figsize=(10,4.8))
fig.subplots_adjust(top=.72,bottom=.21,left=.085,right=.96,wspace=.32)
navy,blue,amber,green = '#172f47','#2366aa','#b14d1a','#08725d'
fig.text(.045,.91,'How electric repulsion sets a finite size',size=19,color=navy,weight='bold')
fig.text(.045,.83,'Conditional winding model   /   Opposite charges have the same energy profile.',size=11)
s = np.geomspace(.25,4,401)
grad = s*result['I2']
electric = result['IC']/s
for y,label,col in [(grad,'Gradient',blue),(electric,'Electric',amber),(grad+electric,'Total',navy)]:
    ax.plot(s,y,label=label,color=col,lw=2.5)
ax.scatter(1,result['I'],s=38,color=navy,zorder=4)
ax.annotate('4.704',(1,result['I']),xytext=(-14,11),textcoords='offset points',color=navy)
ax.set_xscale('log')
ax.set_xticks([.25,.5,1,2,4],['¼','½','1','2','4'])
ax.set(xlabel='Size relative to equilibrium',ylabel='Energy in model units',ylim=(0,12))
ax.legend(ncol=3,fontsize=8,frameon=False,columnspacing=.9,handlelength=1.4,loc='upper center')
ax.set_title('Competing energies',color=navy,weight='bold')
r = profile['x']/result['half']
bx.plot(r,profile['fraction'],color=green,lw=2.6)
bx.plot([0,1,1],[.5,.5,0],ls='--',color='#86959e')
bx.scatter([1,4],[.5,.99936379],color=green,zorder=4)
bx.annotate('50%',(1,.5),xytext=(8,-8),textcoords='offset points',color=green)
bx.annotate('99.94%',(4,1),xytext=(-20,-20),textcoords='offset points',color=green)
bx.set(xlabel='Radius in half-charge radii',xlim=(0,4.45),ylim=(0,1.07))
bx.yaxis.set_major_formatter(PercentFormatter(1))
bx.set_title('Enclosed charge',color=navy,weight='bold')
for a in (ax,bx):
    a.spines[['top','right']].set_visible(False)
    a.grid(axis='y',alpha=.2)
fig.text(.045,.04,'The horizontal scales come from the model. Neither is a measured electron radius.',fontsize=9,color=navy)
fig.savefig(base/'balance.png',dpi=150)
plt.close(fig)
