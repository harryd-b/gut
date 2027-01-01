"""Paired budgets and interference diagnostic."""
from phase290compare import read,np,folder
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
w=read('windows')
x=np.concatenate([read('poles'),read('fine')]).view(np.recarray)
z=np.sort(x[(x.probe==32)&(x['shift']==0)&(x.h==.0025)&(x.eta==.02)&(x.R==40)],order='s').view(np.recarray)
colors=['#546895','#00796d','#bd4a22']
for key,label,col in zip(['pole','background','total'],['Fast mode','Remainder','Complex sum'],colors):
    a.plot(z.s,z[key],color=col,lw=2,marker='.',label=label)
a.set(title='Interference at radius 32',ylabel='Scaled cubic amplitude')
a.legend(frameon=False,fontsize=8,loc='lower left')
for (start,end),col in zip([(120,200),(210,290),(300,380)],colors):
    d=np.sort(w[(w.n==60)&(w.start==start)&(w.end==end)&(w.R==32)],order='s').view(np.recarray)
    b.semilogy(d.s,d.F3,'o-',color=col,ms=4,label=f'{start}–{end}')
    c.plot(d.s,d.flow*1e9,'o-',color=col,ms=4)
b.set(title='Coherent third harmonic',ylabel='Winding power at radius 32')
b.legend(frameon=False,fontsize=8,loc='lower left',title='Source time',title_fontsize=8)
c.set(title='All outward energy channels',ylabel='Net power at radius 32 × $10^9$')
for ax in [a,b,c]:
    ax.axvline(.2375,color='#909bad',ls='--',zorder=0)
    ax.set_xticks([.236,.237,.238,.239])
    ax.set_xlabel('Input massless share s')
    ax.grid(alpha=.14)
fig.savefig(folder/'loss.png',dpi=145)
