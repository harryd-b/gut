"""Render the size distributions and the magnetic comparison."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from phase195_check import g_e

def plot(out):
    def read(name):
        return np.genfromtxt(out/(name+'.csv'), delimiter=',', names=True)
    p, c, t = map(read, ['density','classical','states'])
    g = t['g'][(t['cells']==36000)&(t['level']==0)&(t['measure']==1)&
               (t['em']==1)&(t['j']==.5)].item()
    fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    navy, teal, orange = '#183854','#007873','#bd481d'
    for em,j,label,color,ls in [(1,0,'Charged, spin 0',navy,':'),
                (1,.5,'Charged, spin ½',teal,'-'),(0,.5,'Neutral, spin ½',orange,'--')]:
        v=p[(p['em']==em)&(p['j']==j)]
        a.plot(v['s'],v['density'],ls,color=color,label=label,lw=2.3)
    a.axvline(1,color='grey',lw=1,label='Static size')
    a.axvline(c[-1]['size'],color='grey',ls='--',lw=1,label='Rotor minimum')
    a.set(xlim=(0,64),ylim=(0,None),xlabel='Size relative to static core',ylabel='Probability density')
    a.legend(frameon=False,fontsize=8,loc='upper right')
    a.set_title('The two spin-½ curves overlap',loc='left',color=navy,weight='bold')
    for i,(name,x,col) in enumerate([('Measured electron',g_e,orange),
                 ('Quantum ground state',g,teal),('Optimised rotor',c[-1]['g_response'],navy),
                 ('Static response',c[0]['g_response'],navy)]):
        b.hlines(i,1.25,x,color=col,lw=2)
        b.scatter(x,i,color=col,s=42)
        b.text(x+.03,i,f'{x:.4f}',va='center',color=col)
        b.text(1.25,i+.17,name,va='bottom',color=col)
    b.set(xlim=(1.24,2.24),ylim=(-.45,3.75),yticks=[],xlabel='Magnetic factor |g|')
    b.set_title('Magnetic response falls short',loc='left',color=navy,weight='bold')
    for ax in (a,b):
        ax.spines[['top','right']].set_visible(False)
    b.spines['left'].set_visible(False)
    fig.savefig(out/'comparison.png',dpi=180)

if __name__=='__main__':
    plot(Path(sys.argv[1]))
