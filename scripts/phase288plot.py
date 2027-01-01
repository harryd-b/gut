from phase288check import read,folder,np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
p=read('poles');t=read('80_0.0001_0_1pulseZ25')
colors=['#546895','#00796d','#bd4a22']
for s,col in zip([24,25,26],colors):
    z=p[(p.percent==s)&(p.dr==.01)]
    a.plot(z.live,z.omega,'o-',ms=3,color=col,label=f's = {s/100}')
a.legend(frameon=False,loc='lower right')
a.set(xlabel='Fraction of metric response',ylabel='Upper angular frequency',title='Restoring gravitational response')
b.plot(t.t,t.Z2*1e5,lw=1,color=colors[1])
b.set(xlabel='Time at infinity',ylabel='Massive displacement × $10^5$',title='Free response near radius 2',xlim=(0,300))
x=read('overlap')
for s,col in zip([.24,.25,.26],colors):
    z=x[x.s==s]
    c.plot(z.t,z.third-z.high,'o-',ms=3,color=col)
c.axhline(0,color='#283543',ls='--')
c.set(title='Phase 286 frequency crossings',xlabel='Cycle start time',ylabel='Third harmonic − upper frequency')
for ax in [a,b,c]:ax.grid(alpha=.15)
fig.savefig(folder/'live.png',dpi=145)
