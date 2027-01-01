"""Audit converged solutions and draw the two distinct spectral features."""
from phase287 import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(name):
    return np.genfromtxt(root/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
s,r,t,a=map(read,['sweep','refine','controls','pathway'])
assert (len(s),len(r),len(t),len(a))==(232,138,28,32)
for x in [s,r,t]:
    assert max(x.balance)<.01 and max(x.change[~x.linear])<1e-7
    assert np.all(x.Z3[x.freq<1/3]==0)
    assert np.all(x.Z4[x.linear]==0) and np.all(x.Z3[x.linear]==0)
    print(len(x),max(x.balance),max(x.core))
checks=[]
for group in t.reshape(-1,7):
    base=group[0];f=base.freq;d=base.width
    fine=r[(r.dr==.0025)&(r.width==d)&(r.freq==f)]
    compare=a[(a.width==d)&(a.freq==f)][0]
    for j in (3,4):
        if j*f<1:continue
        key=f'Z{j}'
        v=group[key]
        slopes=np.log2(v[:2]/v[1:3])
        probe=max(abs(base[key+'r'+str(i)]/v[0]-1) for i in [8,16,32])
        mesh=abs(fine[key][0]/v[0]-1) if len(fine) else None
        check=dict(freq=f,width=d,j=j,power=v[0],exp1=slopes[0],exp2=slopes[1],
                   grid=mesh,outer=abs(v[4]/v[0]-1),cutoff=abs(v[5]/v[0]-1),
                   far=abs(v[6]/v[0]-1),radial=probe,leading=abs(compare[f'leading{j}']/v[0]-1))
        assert max(abs(slopes-2*j))<.02 and max(check[k] or 0 for k in list(check)[6:])<.05
        checks.append(check)
save('checks',checks)
pole=read('collocation')
assert max(abs(pole['real']-.923939))<1e-6
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4),layout='constrained')
teal,red,ink='#00776a','#b54121','#243751'
for d,col in [(.4,teal),(.6,red)]:
    sel=r[(r.dr==.005)&(r.width==d)&(r.freq>1/3)]
    ax.semilogy(sel.freq,sel.Z3,'o-',ms=4,color=col,label=f'Width {d}')
ax.axvline(1/3,color=ink,ls='--',lw=1)
ax.set(title='Third harmonic above threshold',xlabel='Drive frequency',ylabel='Outgoing massive power',xlim=(.33,.392))
ax.legend(frameon=False)
sel=a[(a.width==.4)&(a.freq<.315)]
bx.axvline(pole['real'][0]/3,color=ink,ls='--',lw=1,label='Mode frequency / 3')
bx.plot(sel.freq,sel.leading4*1e25,'o-',ms=4,color=teal,label='Full leading response')
bx.plot(sel.freq,sel.omit3*1e25,'o-',ms=4,color=red,label='Third harmonic removed')
bx.set(title='Fourth harmonic below the third’s threshold',xlabel='Drive frequency',ylabel='Outgoing massive power × $10^{25}$',ylim=(0,4.2))
bx.legend(frameon=False,loc='lower right',fontsize=8)
for ax in [ax,bx]:ax.grid(alpha=.2)
fig.savefig(root/'harmonics.png',dpi=145)
