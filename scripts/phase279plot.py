"""Paired outer probes. Each hold is shown separately."""
from phase279predict import root
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv
import numpy as np
def table(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))
def val(data,key,**query):
    v=[float(r[key]) for r in data if all(r[k]==str(t) for k,t in query.items())]
    assert len(v)==1
    return v[0]
p,c,f=map(table,['profiles','contrasts','predictions'])
fig,axes=plt.subplots(2,3,figsize=(11,6),layout='constrained')
colors=['#006d77','#b54a21']
for pin,(a,b,d) in enumerate(axes):
    for L,col in zip([4,5],colors):
        a.plot([2,3],[val(p,'flux',pin=pin,L=L,W=w,x=0,y=0,step=1,channel=0) for w in [2,3]],
               'o-',color=col,label=f'{L} columns')
        b.plot([2,3],[val(c,'value',pin=pin,L=L,W=w,x=0,y=0,mode='change',probe='S') for w in [2,3]],
               'o-',color=col)
    for ax in [a,b]:
        ax.set_xticks([2,3],['2 rows','3 rows'])
        ax.set_xlim(1.85,3.15)
    a.set_ylabel(['Projected hold','Link moves off'][pin],fontweight='bold')
    q=dict(pin=pin,L=5,W=3,x=0,y=0,mode='change',probe='K3')
    z=[val(c,'value',**q)]+[val(f,k,**q) for k in ['inverse','log','green']]
    d.bar(['Observed','1/r','Log','Graph'],z,color=['#233951']+['#96b2c2']*3)
    d.axhline(0,color='#202d3a',lw=.8)
    for ax in [a,b,d]:
        ax.spines[['right','top']].set_visible(False)
        ax.grid(axis='y',alpha=.18)
        ax.ticklabel_format(axis='y',style='plain',useOffset=False)
axes[0,0].legend(loc='upper left',frameon=False,fontsize=9)
for ax,t in zip(axes[0],['Source-row flux at π/4','Change in S from zero angle','Change in K₃ on 5 × 3']):
    ax.set_title(t,pad=12)
fig.suptitle('Outer-row probes on open grids',fontsize=15)
fig.savefig(root/'width.png',dpi=155)
