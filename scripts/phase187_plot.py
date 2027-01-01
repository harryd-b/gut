"""Plot two complementary necessary tests for a finite cone."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

out = Path(sys.argv[1])
string = pd.read_csv(out/'string.csv')
pairs = pd.read_csv(out/'pairs.csv').query(
    'free==0 and wall==18 and width==0.2 and i==0 and j==2')
fig, (ax,bx) = plt.subplots(1,2,figsize=(10,4.7),layout='constrained')
styles = [('wave','Wave','#203954'),('cutoff','Mesh correction','#24867e'),
          ('resolvent','Bounded nonlocal','#77398a'),('squared','Squared rates','#b94513'),
          ('polynomial','Fixed polynomial','#a67609')]
for law,label,color in styles:
    a = string[string.law==law]
    ax.semilogy(a.level,a.impulse_over_h,'o-',ms=3,label=label,color=color)
    b = pairs[pairs.law==law]
    bx.plot(range(3),b.slope,'o-',ms=5,color=color,alpha=.9)
ax.set(xlabel='Number of mesh halvings',ylabel='Maximum response per unit time',
       title='A. Short-time bound on a string',xticks=range(0,11,2))
ax.legend(frameon=False,fontsize=8,loc='upper left')
bx.set(xlabel='Radial mesh spacing',ylabel='Initial slope at the distant probe',
       title='B. Kick at 0.4, read at 1.6',xticks=range(3),xticklabels=['0.02','0.01','0.005'])
bx.ticklabel_format(axis='y',style='sci',scilimits=(-2,-2))
for a in (ax,bx):
    a.spines[['right','top']].set_visible(False)
    a.grid(axis='y',alpha=.2)
fig.savefig(out/'cone.png',dpi=150)
