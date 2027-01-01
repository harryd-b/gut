"""Post-scan sensitivity check. No change to the registered beta."""
import csv
from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
with (out/"modes.csv").open() as f:
    rows = list(csv.DictReader(f))
shapes = list(dict.fromkeys(r['shape'] for r in rows))
left = max(float(r['beta_max']) for r in rows if r['rank']=='4')
right = min(float(r['beta_min']) for r in rows if int(r['rank'])<=3)
base = float(rows[0]['N'])/float(rows[0]['lam'])
print(left,right,base)
if left >= right:
    raise ValueError('no common interval')
mid = (left+right)/2
for r in rows:
    if int(r['rank'])<=3:
        assert mid<float(r['beta_min'])
    else:
        assert mid>float(r['beta_max'])
fig,ax = plt.subplots(figsize=(9,5.7))
fig.subplots_adjust(left=.11,right=.97,top=.81,bottom=.18)
fig.text(.045,.92,'When do three positive modes fit?',size=18,weight='bold',color='#15314a')
fig.text(.045,.864,'Each line shows where ranks 1–3 fall below the number ceiling and rank 4 exceeds it.',size=10)
ax.axvspan(left,right,color='#a3e4cf',alpha=.7,label='All 13 shapes')
ax.axvline(base,color='#b23e19',ls='--',lw=1.8,label='Registered value')
for i,name in enumerate(shapes):
    group = [r for r in rows if r['shape']==name]
    lo = max(float(r['beta_max']) for r in group if r['rank']=='4')
    hi = min(float(r['beta_min']) for r in group if r['rank']!='4')
    ax.plot([lo,hi],[i,i],lw=3,color='#1b5074',solid_capstyle='butt')
    print(name,lo,hi)
ax.set_yticks(range(len(shapes)),shapes)
ax.invert_yaxis()
ax.set_xlabel('Dimensionless number  β = G N / L²',labelpad=7)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,pad=6)
ax.grid(axis='x',alpha=.2)
ax.legend(loc='lower center',bbox_to_anchor=(.5,-.31),ncol=2,frameon=False)
fig.savefig(out/'window.png',dpi=150)
