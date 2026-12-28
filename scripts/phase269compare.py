"""Independent uniform-mode and current checks, including the fixed pair."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]/'data'/'phase269'
def read(name):return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.12g')
def est(a):
    return [a[0],np.std(a[1:])*np.sqrt(len(a)-2)]
def jk(a):
    return np.concatenate([a.mean(0,keepdims=True),(a.sum(0)-a)/(len(a)-1)])
D=read('diagonal');fit=read('fits');mom=read('moments')
rows=[];comp=[]
for run,name in enumerate(['chains','repeat','extra','pair']):
    x=read(name)
    for arm in np.unique(x[:,1]).astype(int):
        for L in [6,8,12,16,24]:
            s=x[(x[:,0]==L)&(x[:,1]==arm)].reshape(16,2,3,8,-1)
            y=jk(s.mean(1))
            k=2*np.sin(np.pi*np.arange(3)/L)
            e=np.log(y[:,1:,0,11]/y[:,1:,3,11])
            z=np.log(e[:,1]/e[:,0])/np.log(k[2]/k[1])
            rows.append([run,arm,L,*est(e[:,0]),*est(e[:,1]),*est(z)])
            if arm in (0,4):continue
            # At zero momentum the Dirichlet numerator is half the
            # per-link accepted event rate, measured on the same paths.
            activity=y[:,0,0,8:11].sum(1)/6
            power=y[:,0,0,11]
            rate=activity/power
            uniform=np.log(power/y[:,0,3,11])
            comp.append([run,arm,L,*est(activity),*est(power),*est(rate),*est(uniform),*est(rate-uniform)])
save('powers','run,arm,L,E1,se1,E2,se2,z,seZ',rows)
save('uniform','run,arm,L,activity,seActivity,D,seD,activityOverD,seRate,E01,seE,difference,seDiff',comp)
# Follow-up after a 4.80-error loop split and a 3.47-error matched
# electric discrepancy in run 2. Compare independent chain halves.
follow=[]
x=read('check')
for L,m in [(8,1),(16,2)]:
    s=x[(x[:,0]==L)&(x[:,4]==m)].reshape(48,2,8,-1)
    assert np.all(s[:,:,:,2]==400+np.arange(48)[:,None,None])
    d=jk(s[:,1,0,24]-s[:,0,0,24])
    y=jk(s[:,:,:,11].mean(1))
    e=np.log(y[:,0]/y[:,3])
    follow.append([L,m,*est(d),*est(e)])
save('followup','L,m,splitLong,seSplit,E,se',follow)
print('check',follow)
names=['Closed loops','y = 1/8, r = 1','y = 1/2, r = 1','y = 1/2, r = 1/4','One pair']
colors=['#253f65','#007e74','#b04b28','#8056a3','#a36a07']
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.35),layout='constrained')
for arm in [2,1,3,0]:
    f=fit[(fit[:,0]==0)&(fit[:,1]==arm)&(fit[:,2]==1)&(fit[:,3]==1.01)][0]
    k=np.linspace(0,1,100)
    a.plot(k,f[18]+k*k*f[20],color=colors[arm],label=names[arm])
    sel=D[(D[:,0]==0)&(D[:,1]==arm)&(D[:,3]==1)&(D[:,5]==1)&(D[:,6]==0)]
    a.errorbar(sel[:,4],sel[:,9],sel[:,10],fmt='o',ms=4,color=colors[arm])
    if arm:
        a.errorbar([0],[f[13]],[f[14]],fmt='s',mfc='white',color=colors[arm],capsize=3)
a.set(xlabel='Lattice momentum',ylabel='Electric effective energy',title='Mobile charges shift the low-momentum energy')
a.legend(frameon=False,fontsize=8)
for arm in [2,1,3,4]:
    r=2 if arm==4 else 0
    x=mom[(mom[:,0]==r)&(mom[:,1]==arm)&(mom[:,3]==1)]
    b.errorbar(x[:,2],x[:,11],x[:,12],fmt='o-',color=colors[arm],label=names[arm],ms=4)
L=np.linspace(6,24)
b.plot(L,2/L**3,'--',color='#525659',label='One-pair upper bound')
b.set(yscale='log',xlabel='Lattice side length',ylabel='Accepted events per link per unit time / 2',
      xticks=[6,8,12,16,24],title='One pair becomes dilute as volume grows')
b.legend(frameon=False,fontsize=8,loc='center right')
for ax in [a,b]:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(alpha=.15)
fig.savefig(root/'matter.png',dpi=140)
