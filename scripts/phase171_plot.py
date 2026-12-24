"""Ground-state cut dependence and a transient response to squeezing."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(sys.argv[1])
def load(name):
    return np.loadtxt(out/(name+'.csv'), delimiter=',', skiprows=1)

cuts = load('cuts')
src = load('source')
fig, (a,b) = plt.subplots(1, 2, figsize=(11.5, 4.5))
fig.subplots_adjust(left=.08, right=.98, top=.81, bottom=.23, wspace=.28)
ink, blue, rust = '#142e44', '#006e72', '#b64a26'
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(colors=ink)
    ax.grid(axis='y', alpha=.18)
for h, color, style in ((.04,ink,':'),(.02,rust,'--'),(.01,blue,'-')):
    m = cuts[(cuts[:,0]==18)&(cuts[:,1]==h)]
    y = m[m[:,2]==0,4]-m[m[:,2]==1,4]
    a.plot([.5,1,2],y,marker='o',ls=style,color=color,label=f'Step {h:g}')
a.set(xlabel='Radius of the split',ylabel='Entropy difference (nats)',xticks=[.5,1,2],ylim=(0,.13))
a.set_title('Charged minus free radial ground state',loc='left',weight='bold',color=ink)
a.legend(frameon=False)
for squeeze,color in ((2,blue),(.5,rust)):
    m = src[(src[:,0]==18)&(src[:,1]==.01)&(src[:,2]==.0125)&(src[:,3]==squeeze)]
    b.plot(m[:,4],m[:,-1],color=color,label=f'Squeeze factor {squeeze:g}',lw=2)
b.set(xlabel='Time in model units',ylabel='Scaled mean response at radius 0.4',xlim=(0,12))
b.set_title('The induced field disturbance fades',loc='left',weight='bold',color=ink)
b.legend(frameon=False)
fig.text(.08,.04,'Left compares two backgrounds. Right changes fluctuations at fixed charge and keeps only the leading nonlinear response.', color=ink)
fig.savefig(out/'feedback.png',dpi=150)
