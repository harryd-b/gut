"""Visual comparison of local transfer, outward flux and phase alignment."""
from phase289seed import folder,np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def table(name):
    return np.genfromtxt(folder/(name+'.csv'),names=True,delimiter=',').view(np.recarray)
p=table('transfer')
q=table('alignment')
p=np.sort(p[(p.a==.005)&(p.n==60)],order='s').view(np.recarray)
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
teal,ink,amber='#007668','#263d57','#aa481b'
a.plot(p.s,p.scaled,'o-',color=teal,ms=4)
a.set(ylabel='Third harmonic / initial amplitude³',title='Local massive response at radius 2',ylim=(0,1.05))
b.plot(p.s,p.F16*1e15,'o-',color=ink,ms=4)
b.set(ylabel='Coherent winding power × $10^{15}$',title='Outward signal at radius 16',ylim=(0,9.5))
for ax in [a,b]:
    ax.axvline(.237023,ls='--',color='#777777',label='3:1 crossing')
    ax.set_xlabel('Input massless share s')
    ax.set_xticks([.235,.236,.237,.238,.239])
    ax.legend(loc='upper left' if ax==a else 'upper right',frameon=False,fontsize=9)
a.legend(loc='lower center',frameon=False)
for v,col,label in [(5e-7,teal,'Weak seed'),(.0001,amber,'Strong seed')]:
    z=q[(q.b==v)&(q.span==30)]
    c.plot(z.t,z.alignment,color=col,label=label,lw=2.4)
    c.plot(z.t[::3],z.passive[::3],ls='none',marker='o',ms=5,mfc='white',mec=ink,
           label='Separate runs added' if v==.0001 else None)
c.set(ylabel='Phase concentration',xlabel='Time at infinity',title='Does the fast mode lock?',ylim=(-.06,1.08))
c.legend(frameon=False,loc='center right',fontsize=9)
for ax in [a,b,c]:ax.grid(alpha=.14)
fig.savefig(folder/'transfer.png',dpi=145)
