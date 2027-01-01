"""Convergence, leakage checks and summary plot."""
from phase292ray import out,np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
w=load('waves')
r=load('ray')
def poles(h,R):
    return w[(w.s==.2375)&(w.kappa==.19)&(w.h==h)&(w.R==R)&(w.omega>0)]
a,b,c=poles(.004,12),poles(.002,12),poles(.002,20)
for u,v in [(a,b),(b,c)]:
    assert np.array_equal(u.ell,v.ell)
    print('omega, relative gamma',max(abs(u.omega-v.omega)),max(abs(u.gamma/v.gamma-1)))
    assert max(abs(u.omega-v.omega))<1e-5 and max(abs(u.gamma/v.gamma-1))<.001
print('flux',max(abs(c.fluxGamma/c.gamma-1)))
assert max(abs(c.fluxGamma/c.gamma-1))<.001
for m in [0,1]:
    print('first inside',m,min(c.ell[(c.mass==m)&c.inside]))
for key in ['oddTime','oddRadius','oddMomentum']:
    def values(n,amp=.0001,s=.05):
        return r[key][(r.n==n)&(r.amp==amp)&(r.sampling==s)]
    large=values(120)
    print(key,large)
    for x,y in [(large,values(80)),(values(80),2*values(80,.00005)),(large,values(120,s=.1))]:
        print(np.linalg.norm(x-y)/np.linalg.norm(x))
assert len(r)==32 and len(w)==162
fig,ax=plt.subplots(1,3,figsize=(13,4.4),layout='constrained')
navy='#183453';teal='#087d75';rust='#be5429'
for z in ax:
    z.spines[['top','right']].set_visible(False)
    z.grid(axis='y',alpha=.2)
    z.set_axisbelow(True)
d=c[c.mass==0]
ax[0].plot(d.ell,d.omega/d.top,'o-',color=teal,ms=4)
ax[0].axhline(1,color=rust,ls='--')
ax[0].annotate('First below barrier (11)',(11,d.omega[5]/d.top[5]),xytext=(16,1.008),arrowprops=dict(arrowstyle='->'))
ax[0].set(xlabel='Angular degree ℓ',ylabel='Frequency / barrier frequency',title='Onset of trapping')
for s,color in [(.236,navy),(.2375,teal),(.24,rust)]:
    e=w[np.isclose(w.s,s)&(w.kappa==.19)&(w.mass==0)&(w.h==.002)&(w.R==12)&(w.ell>=16)&(w.ell<=48)]
    ax[1].semilogy(e.ell,e.gamma,'o-',label=f's = {s}',color=color,ms=4)
ax[1].legend(frameon=False)
ax[1].set(xlabel='Angular degree ℓ',ylabel='Amplitude decay rate',title='Leakage across backgrounds')
for j,label in enumerate(['Both fields','Longitudinal only']):
    z=r[(r.n==120)&(r.sampling==.05)&(r.onlyZ==j)]
    ax[2].bar(np.arange(4)+.18*(2*j-1),z.oddRadius*1e6,.35,label=label,color=[teal,rust][j])
ax[2].axhline(0,color=navy,lw=.8)
ax[2].set_xticks(range(4),['Slow','Fast','Upper 1','Upper 2'])
ax[2].set(ylabel='Radial shift × 10⁶ (model units)',title='Ray displacement after two turns')
ax[2].legend(frameon=False,fontsize=9)
fig.suptitle('Phase 292    |    Transverse Maxwell probes and live ray response',color=navy,weight='bold',fontsize=15)
fig.savefig(out/'trapping.png',dpi=145)
