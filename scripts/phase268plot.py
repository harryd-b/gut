from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]/'data'/'phase268'
def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)
e=load('energies')
p=load('transfer')
s=load('rings')
fig,axes=plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
navy='#183857';teal='#007e76';orange='#b04a27'
a,b,c=axes
r=e[(e[:,0]==2)&(e[:,2]==1)&(e[:,4]==0)&(e[:,5]==0)&(e[:,6]==1)]
x=np.linspace(.25,1)
a.plot(x,r[0,9]*x,'--',color=orange,label='Linear guide')
a.plot(x,r[0,9]*x**2,color=teal,label='Quadratic guide')
a.errorbar(r[:,3],r[:,9],r[:,10],fmt='o',ms=5,color=navy,label='Vector mode')
a.set(title='Original flux model',xlabel='Lattice momentum',ylabel='Effective energy at time 1')
a.legend(frameon=False,fontsize=9)
for i,color,label in [(0,teal,'Exchange with diagonal'),(1,orange,'Exchange alone')]:
    r=s[(s[:,1]==i)&(s[:,2]==1)]
    b.plot(r[:,3],r[:,4],'o-',color=color,label=label)
b.set(title='Added binary mode',xlabel='Lattice momentum',ylabel='Excitation energy')
b.legend(frameon=False,fontsize=9)
r=p[np.isclose(p[:,3],np.pi/4)]
c.plot(r[:,0],r[:,5],'o-',color=orange,label='Loop')
c.plot(r[:,0],r[:,7],'s--',color=navy,label='Electric flux')
c.set(title='Transfer from the linear mode',xlabel='Ring length',ylabel='Weight in units of mean cosine squared',xticks=r[:,0])
c.legend(frameon=False,fontsize=9)
for ax in axes:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
fig.savefig(root/'fields.png',dpi=135)
