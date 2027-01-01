"""Visual summary of the fine-grid experiments."""
from phase286check import root
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(name):
    return np.genfromtxt(root/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
cy=read('cycles')
bu=read('budgets')
sp=read('spectra')
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
colors=['#546895','#00796d','#bd4a22']
a.axhline(1,ls='--',color='#555555',lw=1)
for i,s in enumerate([24,25,26]):
    name=f'160_0.001_0_1long{s}'
    v=cy[cy.run==name]
    a.plot(v.t+v.period/2,v.third,'o-',color=colors[i],label=f's = {s/100}',ms=3)
    z=bu[(bu.run==name)&(bu.R==32)][0]
    value=100*z.massive/(z.field+z.massive)
    c.bar(i,value,color=colors[i],width=.6)
    c.text(i,value+.13,f'{value:.2f}%',ha='center')
a.legend(frameon=False,loc='lower right')
a.set(title='Third harmonic of the core',xlabel='Time at infinity',ylabel='Angular frequency / massive threshold',ylim=(.6,1.3))
for start,col,name in [(40,'#667790','Early'),(220,'#00796d','Late')]:
    z=sp[(sp.R==32)&(sp.start==start)&(sp.channel=='Z')]
    b.plot(z.omega,1e9*z.binPower,color=col,label=name,lw=2)
b.axvline(1,ls='--',color='#555555',lw=1)
b.set(title='Massive flux at s = 0.25',xlabel='Angular frequency',ylabel='Signed power per bin × $10^9$',xlim=(.8,1.5))
b.legend(frameon=False)
c.set(title='Massive share of net outflow',xlabel='Input massless share s',ylabel='Percentage at radius 32 by t = 400',ylim=(0,7.5))
c.set_xticks(range(3),['0.24','0.25','0.26'])
for ax in [a,b,c]:
    ax.set_axisbelow(True)
    ax.grid(axis='y',alpha=.18)
fig.savefig(root/'channels.png',dpi=145)
