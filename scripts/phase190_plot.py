"""Plot centre diagnostics and the independent packet predictions."""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(sys.argv[1])
def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')

a = read('motion')
r = a[(a['h']==.04)&(a['case']=='right')]
p = read('prediction')
fig,(ax,bx) = plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
navy,orange,teal = '#18344f','#b04416','#067d74'
ax.plot(r['t'],r['level'],label='Midpoint of field',color=orange)
ax.plot(r['t'],r['projection'],label='Fitted core position',color=navy,lw=2.2)
ax.axhline(-.08**2*4*np.sqrt(np.pi)/8,color=teal,ls='--',label='Predicted final shift')
ax.set(title='One wave packet moving right',xlabel='Time',ylabel='Core displacement')
ax.legend(frameon=False,fontsize=8,loc='lower right')
x = np.linspace(0,.0017)
for width,c in ((3,orange),(4,navy)):
    bx.plot(x*1000,x*1000*width*np.sqrt(np.pi)/8,color=c,label=f'Width {width}')
    for k,m,size in ((1.8,'o',95),(2.2,'+',45)):
        z = p[(p['width']==width)&(p['k']==k)]
        bx.scatter(1000*z['eps']**2,-1000*z['measured'],marker=m,s=size,
                   color=c,**({'facecolors':'none'} if m=='o' else {}))
bx.set(title='Eight new tests of the prediction',xlabel='Amplitude squared × 1,000',
       ylabel='Leftward shift × 1,000')
bx.legend(frameon=False,fontsize=8)
for a in (ax,bx):
    a.spines[['top','right']].set_visible(False)
    a.grid(axis='y',alpha=.15)
fig.savefig(out/'motion.png',dpi=150)
