"""Resolved-mass sensitivity and checks of the clock-to-generator proposal."""
from phase297 import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)

def shells(n,R):
    edges=np.geomspace(.0001,R,n+1)
    sol=background(s*100,k)
    enclosed=edges*sol(np.log(edges))[4]/D
    weights=np.diff(enclosed)
    weights[0]+=enclosed[0]
    assert weights.min()>0 and enclosed[-1]<1
    # Put missing tail at the truncation radius and vary that radius.
    radii=np.r_[np.sqrt(edges[1:]*edges[:-1]),R]
    weights=np.r_[weights,1-enclosed[-1]]
    def kernel(d):
        a=radii[:,None];b=radii[None,:]
        lo=abs(d-b);hi=d+b
        # Integrate u/max(a,u) from |d-b| to d+b, divided by 2 d b.
        def primitive(u):return np.minimum(a,u)**2/(2*a)+np.maximum(u-a,0)
        return weights@((primitive(hi)-primitive(lo))/(2*d*b))@weights
    for d in [4,8,16,32,64]:
        rate=grav*(kernel(d)-kernel(np.hypot(d,width)))
        yield record(state(rate*10000),d=d,n=n,R=R,tail=weights[-1],rate=rate,ratio=rate/rates(d)['gravity'])

def test():
    r=list(z for R in [40,80] for n in [256,512] for z in shells(n,R))
    write('shells',r)
    assert max(abs(u['ratio']-w['ratio']) for u,w in zip(r[-5:],r[-10:-5]))<.001
    print('shells',[(u['d'],u['ratio'],u['fixed']) for u in r[-5:]])
    rows=[]
    for d in [4,8,16,32,64]:
        R=np.hypot(d,width)
        t=10000.
        distances=np.array([[d,R],[R,d]])
        tau=t*(1-G*mass/distances)
        raw=-mass*tau
        shifted=raw+np.array([.16,7.3])[:,None]+np.array([5.4,-.54])
        def invariant(m):return (m[0,0]+m[1,1]-m[1,0]-m[0,1])/2
        a=invariant(raw)
        assert abs(a-invariant(shifted))<1e-11 and abs(a-t*rates(d)['gravity'])<1e-11
        # Local redshifts with the same two rates. Their sum has zero mixed difference.
        local=-mass*(tau[:,0,None]+tau[0,None,:])
        u=np.exp(1j*local.ravel())
        ctrl=u[:,None]*start*u.conj()
        assert diagnostic(ctrl)['negativity']<1e-10
        rho=state(a)
        K0=generator(rho)
        # Least-squares projection onto a constant and the physical ZZ generator.
        residual=K0-np.trace(K0)*Id/4-np.trace(K0@ZZ)*ZZ/4
        frac=np.linalg.norm(residual)/np.linalg.norm(K0-np.trace(K0)*Id/4)
        assert abs(frac-1)<1e-11
        rows.append(dict(d=d,deltaTau=tau[0,1]-tau[0,0],phase=a,shiftedPhase=invariant(shifted),
                         localPhase=invariant(local),localNegativity=diagnostic(ctrl)['negativity'],generatorResidual=frac))
    write('clocks',rows)
    y=load('phase');z=load('distance');b=load('detector');c=load('controls')
    print('max signal',max(max(x.signal) for x in [y,z,b,c]),'detector recovery',max(b.recovery))
    assert max(b.recovery)<1e-11 and max(b.signal)<1e-11
    assert min(b.negativity)<1e-10 and b.negativity[-1]>.4
    assert max(abs(z.modularDrift))<1e-10
    q=load('split')
    assert max(abs(q.total))<1e-7
    a=load('axis')
    fig,ax=plt.subplots(1,3,figsize=(14,4.7),layout='constrained')
    navy='#153658';teal='#087d75';rust='#be5429'
    for panel in ax:
        panel.spines[['top','right']].set_visible(False)
        panel.grid(alpha=.18)
        panel.set_axisbelow(True)
    for d,col in [(1,navy),(4,teal),(8,rust)]:
        u=a[a.d==d]
        ax[0].plot(u.z,u.winding,color=col,label=f'd = {d}')
    ax[0].set(xlabel='Position along axis',ylabel='Signed winding density',title='One field, two opposite cores')
    ax[0].legend(frameon=False,loc='upper right',fontsize=9)
    for label,model,kind,col in [('Fixed hold','gravity','fixed',navy),('Hold ∝ d³','gravity','cubic',teal),('Isolated transport','localOnly','transport',rust)]:
        u=z[(z.model==model)&(z.kind==kind)]
        ax[1].plot(np.arange(5),u.optimal,color=col,marker='o',label=label,ls='--' if model=='localOnly' else '-')
    ax[1].axhline(2,color='gray',ls=':')
    ax[1].set(xticks=range(5),xticklabels=['4','8','16','32','64'],xlabel='Separation d',ylabel='Optimised CHSH',title='Preparation and persistence',ylim=(1.35,2.7))
    ax[1].legend(frameon=False,fontsize=8,loc='lower center',ncol=2)
    u=b[b.d==4]
    ax[2].plot(u.fraction,u.negativity,color=teal,lw=2.5,label='Entanglement negativity')
    ax[2].plot(u.fraction,u.joint/np.sqrt(2)/np.arctanh(v),color=navy,label='Relative modular strength')
    ax[2].set(xlabel='Detector phase difference / π',title='A reversible gravitational record',ylim=(-.05,1.3))
    ax[2].legend(frameon=False,fontsize=8)
    fig.suptitle('Phase 297    |    Temporal individuality in a conditional two-path model',weight='bold',color=navy,fontsize=15)
    fig.savefig(out/'temporal.png',dpi=140)

if __name__=='__main__':test()
