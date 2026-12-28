"""Diagnostics of the heavy-mode coupling and campaign checks."""
from phase296search import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)

def window(r0,inner):
    obj=Quad(h=.02,R=140)
    # Modify only cross terms involving B, symmetrically, retaining diagonal binding.
    r=np.repeat(obj.r,4)
    for j in range(1,8):
        mask=(np.arange(len(r)-j)%4==3)^((np.arange(len(r)-j)+j)%4==3)
        f=.5*(1-np.tanh(((r[j:]+r[:-j])/2-r0)/(.1*r0)))
        weight=np.where(mask,f if inner else 1-f,1.)
        for mat in [obj.C,obj.K]:
            mat[7+j,:-j]*=weight
            mat[7-j,j:]*=weight
    a=outgoing(obj,.994876-2e-9j)
    return dict(radius=r0,retained='inner' if inner else 'outer',**a)

if __name__=='__main__':
    p=read('poles');s=read('survey');c=read('candidates')
    a=read('controls');prof=read('profile');fine=read('fine')
    assert np.allclose(fine.s,p.s[:15]) and np.allclose(fine.kappa,p.kappa[:15])
    print('fine damping',fine.gamma.reshape(5,3),max(abs(fine.gamma/p.gamma[:15]-1)))
    assert len(p)==19 and len(s)==19*53
    assert np.min(p.gamma[p.isolated==0])>0 and abs(p.gamma[p.isolated==1][0])<1e-14
    assert max(abs(p.fluxError))<1e-12 and max(s.error)<1e-7
    assert max(c.originalError)<1e-7 and min(c.traceNorm[c.isolated==0])>1e-6
    assert min(c.traceNorm[c.isolated==1])<1e-11
    print(len(c),len(s),max(c.originalError),max(s.error),max(abs(p.fluxError)),min(c.traceNorm[c.isolated==0]))
    rows=[window(t,i) for t in (.5,1.5,3,6,10) for i in [True,False]]
    save('windows',rows)
    for row in rows:print(row['radius'],row['retained'],row['w']-a.w[3],row['gamma']/a.gamma[3])
    fig,ax=plt.subplots(1,3,figsize=(13.5,4.7),layout='constrained')
    navy='#183453';teal='#087d75';rust='#be5429'
    for q in ax:
        q.spines[['top','right']].set_visible(False)
        q.grid(alpha=.18)
        q.set_axisbelow(True)
    z=a[4]
    ax[0].plot(prof.r,prof.massiveDensity,color=navy,lw=2)
    ax[0].fill_between(prof.r,prof.massiveDensity,color=navy,alpha=.09)
    ax[0].axvline(.483122,color=rust,ls='--',label='Light ring')
    ax[0].axvline(z.peak,color=teal,ls=':',label=f'Peak at {z.peak:.1f}')
    ax[0].set(xlim=(-2,90),xlabel='Model radius',ylabel='Squared amplitude per unit radius',title='Massive field profile')
    ax[0].legend(frameon=False,fontsize=9)
    shares=[z.YShare,z.AShare,z.GShare]
    ax[1].barh(['Winding','Maxwell','Gravity'],shares,color=[rust,teal,navy],height=.48)
    ax[1].set(xscale='log',xlim=(1e-4,5),title='Open radiation channels',xlabel='Fraction of outgoing flux (log scale)')
    for i,t in enumerate(shares):ax[1].text(t*1.14,i,f'{t*100:.3g}%',va='center',fontsize=9)
    for g,color,marker in zip([.1898,.19,.1902],[teal,navy,rust],['o','x','+']):
        t=fine[fine.kappa==g]
        ax[2].plot(t.s,t.gamma*1e9,marker=marker,color=color,label=f'κ = {g}',lw=1,ms=6)
    ax[2].set(xlabel='Massless share s',ylabel='Amplitude decay rate × 10⁹',title='Joint coupling scan')
    ax[2].legend(frameon=False,fontsize=9)
    fig.suptitle('Phase 296    |    A long-lived axial quadrupole outside the core',color=navy,weight='bold',fontsize=15)
    fig.savefig(out/'quadrupole.png',dpi=145)
