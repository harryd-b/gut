"""Tabulate standing-wave bounds and plot the axial response."""
from phase294pair import np,dest
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(name):
    return np.genfromtxt(dest/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
p=read('pairs');c=read('cycles');r=read('rotation');v=read('profiles');j=read('response')
assert len(p)==54 and max(p.crossError)<1e-8
assert max(abs(r.balance))<1e-7 and max(abs(j.reciprocity))<1e-7
print('errors',max(p.crossError),max(abs(r.balance)),max(abs(j.reciprocity)),max(abs(j.balance)))
def main(z,l):
    return z[(z.ell==l)&(z.amp!=0)&(z.n==80)&(z.R==6)&(z.dt==.005)]
for l in (32,64):
    m=main(p,l);a=main(c,l)
    print(l,len(m),sum(m.maxGain>0),sum(m.minGain>0),sum(m.both),max(m.maxGain),min(m.minFlux))
    print('intervals',len(a),sum(a.maxGain>0),sum(a.minGain>0),max(a.maxGain),min(a.minFlux))
    print('span',min(m.spanMax),max(m.spanMax),sum(m.spanMax>0))
for dt in (.005,.0025,.00125):
    select=lambda z:z[(z.dt==dt)&(z.ell==64)&(z.onlyZ==0)&(z.seed!='slow')&(z.amp!=0)&(z.R==6)]
    m=select(p);a=select(c)
    print('sensitivity',dt,len(a),sum(a.maxGain>0),max(a.maxGain),max(m.spanMax),max(m.maxGain))
print('all spans',max(p.spanMax[p.amp!=0]),'minimum flux',min(c.minFlux))
print('inertia change',1-r.inertia[2]/r.noDrag[2])
navy='#183453';teal='#087d75';rust='#be5429'
fig,ax=plt.subplots(1,3,figsize=(13,4.7),layout='constrained')
for q in ax:
    q.spines[['top','right']].set_visible(False)
    q.grid(alpha=.18)
    q.set_axisbelow(True)
z=v[(v.n==8000)&(v.r<2)]
ax[0].plot(z.r,z.drag,color=navy,lw=2.5)
ax[0].axvline(.483122,color=rust,ls='--',label='Stable light ring')
ax[0].set(xlabel='Model radius',ylabel='Frame rate / core rate',title='Slow rotation')
ax[0].legend(frameon=False)
z=j[j.n==8000]
ax[1].bar(z.ell,z.dragFraction,width=9,color=teal,label='Induced opposing response')
ax[1].bar(z.ell,z.asymptoticJ,width=9,bottom=z.dragFraction,color=navy,label='Net change at infinity')
ax[1].set(xticks=z.ell,ylim=(0,1.3),xlabel='Angular degree ℓ',ylabel='Fraction of applied angular momentum',title='Fixed core rotation rate')
ax[1].legend(frameon=False,fontsize=9)
m=main(p,64)
for i,f in enumerate(['maxGain','spanMax']):
    vals=np.sort(1e6*m[f])
    ax[2].scatter(np.arange(16),vals,color=[rust,teal][i],s=26,label=['Fixed time 0 to 100','First to last clock return'][i])
ax[2].axhline(0,color=navy,lw=1)
ax[2].set(xlabel='Runs ranked separately',ylabel='Best energy change (ppm)',title='Standing waves at ℓ = 64',ylim=(-26,33))
ax[2].legend(frameon=False,fontsize=9,loc='upper left')
fig.suptitle('Phase 294    |    Frame dragging and equal counter-rotating waves',color=navy,weight='bold',fontsize=15)
fig.savefig(dest/'rotation.png',dpi=140)
