"""Visual comparison of all within-shape mass ratios."""
import csv,sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator,FixedFormatter

out=Path(sys.argv[1])
rows=list(csv.DictReader((out/'models.csv').open()))
names=list(dict.fromkeys(r['law'] for r in rows))
labels=['Carrier length','Length squared','Scalar eigenvalue','Square root','Distance rate']
fig,axes=plt.subplots(1,2,figsize=(11,4.9),sharey=True)
fig.subplots_adjust(left=.18,right=.967,top=.75,bottom=.22,wspace=.1)
dark='#172b44'
fig.text(.032,.91,'Charged-lepton mass ratios',fontsize=20,color=dark,weight='bold')
fig.text(.032,.84,'Each geometry is normalized to its first level. Both panels use the same logarithmic scale.',fontsize=11,color=dark)
for ax,k,title in zip(axes,('2','3'),('Muon / electron','Tau / electron')):
    subset=[r for r in rows if r['rank']==k]
    target=float(subset[0]['target'])
    ax.axvline(target,color='#aa431b',lw=1.6)
    ax.text(target*.88,4.65,f'PDG  {target:,.2f}',ha='right',va='center',color='#aa431b',fontsize=10,weight='bold')
    for j,key in enumerate(names):
        r=[v for v in subset if v['law']==key]
        vs=[float(v['ratio']) for v in r]
        y=4-j
        ax.plot([min(vs),max(vs)],[y,y],color='#269789',lw=6,solid_capstyle='round')
        ax.scatter(vs,[y]*len(vs),s=16,color='#269789',alpha=.6)
        ax.scatter([vs[0]],[y],s=56,color=dark,edgecolors='white',linewidth=.75,zorder=5)
        ax.text(max(vs)*1.32,y,f'{vs[0]:.2f}',color=dark,va='center',fontsize=10)
    ax.set_xscale('log')
    ax.set_xlim(.72,5200)
    ax.set_ylim(-.6,5.05)
    ax.set_yticks(range(5),labels[::-1])
    ax.xaxis.set_major_locator(FixedLocator([1,10,100,1000]))
    ax.xaxis.set_major_formatter(FixedFormatter(['1','10','100','1,000']))
    ax.minorticks_off()
    ax.set_title(title,fontsize=12,weight='bold',color=dark,loc='left')
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#dae4e9')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=8,colors=dark)
fig.text(.032,.086,'Dark point and number = regular surface O      •      Green span = range across 13 geometries',color=dark,fontsize=10)
fig.text(.032,.036,'Reference values from the PDG 2025 lepton summary. The five assignments are numerical controls.',color='#465870',fontsize=9)
fig.savefig(out/'ratios.png',dpi=165)
