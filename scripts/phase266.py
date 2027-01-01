"""Whole-chain errors. Keep the two independent runs separate."""
import numpy as np
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[1]/'data'
def read(path):
    return np.loadtxt(root/(path+'.csv'),skiprows=1,delimiter=',')
def save(name,header,rows):
    np.savetxt(root/'phase266'/f'{name}.csv',rows,delimiter=',',header=header,comments='',fmt='%.12g')

def jk(a):
    return np.concatenate([a.mean(0,keepdims=True),(a.sum(0)-a)/(len(a)-1)])
def est(a):
    return [a[0],np.std(a[1:])*np.sqrt(len(a)-2)]
def ok(a):
    x,s=est(a)
    return x>3*s and np.all(a>0)
def ratio(a,b):
    return est(a/b) if ok(b) else [np.nan]*2
def slope(a,b,t):
    return np.log(a/b)/t if ok(a) and ok(b) else np.full(len(a),np.nan)

base=read('phase264/chains')
times=np.array([0,.25,.5,1,2,4,8,16,32])
corr=[];slopes=[];test=[];powers=[];warps=[];diagnostics=[]
for run,name in enumerate(['chains','repeat','extra']):
    raw=read('phase266/'+name)
    N=48 if run==2 else 16
    assert np.isfinite(raw).all()
    for L in ([6,12,24] if run==2 else [6,8,12,16,24]):
        for m in [1,2]:
            k=2*np.sin(np.pi*m/L)
            sel=raw[(raw[:,0]==L)&(raw[:,4]==m)]
            for p in np.unique(sel[:,3]):
                rows=sel[sel[:,3]==p].reshape(N,2,9,10)
                assert np.all(rows[:,:,:,5]==times)
                assert np.all(rows[:,:,:,1]==np.arange(N)[:,None,None]+100*run)
                assert np.all(rows[:,:,:,2]==np.arange(2)[None,:,None])
                a=rows[:,:,:,6:]
                mean=jk(a.mean(1))
                if p==0:
                    flat=mean
                    ref=base[(base[:,0]==L)&(base[:,1]==0)&(base[:,5]==0)&(base[:,6]==m)]
                    ref=ref[:,[9,10,11,12]].reshape(16,2,4).mean(1)
                    ref[:,3]*=k/2
                    for j in range(4):
                        x,s=est(mean[:,0,j])
                        y,h=est(jk(ref[:,j]))
                        b,u=est(jk(a[:,1,0,j]-a[:,0,0,j]))
                        test.append([run,L,m,j,x,y,(x-y)/np.hypot(s,h),b/u])
                else:
                    np.testing.assert_array_equal(mean[:,:,0],flat[:,:,0])
                for i,t in enumerate(times):
                    D,T,B,X=mean[:,i].T
                    key=[run,L,m,k,p,t]
                    overlap=est(X/np.sqrt(D*T)) if ok(D) and ok(T) else [np.nan]*2
                    corr.append(key+sum((est(q) for q in (D,T,B,X)),[])+ratio(B,T)+overlap)
                    if p==0 and ok(D) and ok(T):
                        # Same-chain expectation of the bracket, not a canonical identity.
                        bracket=2*mean[:,0,3]/k
                        diagnostics.append(key+est(bracket)+est(np.sqrt(T/D)/bracket)
                                           +est(k*k/(2*mean[:,0,0])))
                    if p:
                        warps.append(key+est(B-flat[:,i,2])+est(T-flat[:,i,1]))
                    if i==0:continue
                    dt=t-times[i-1]
                    e=[slope(x,y,dt) for x,y in zip(mean[:,i-1].T,mean[:,i].T)]
                    slopes.append(key+[times[i-1]]+sum((est(q) for q in e),[])+est(e[1]-e[0]))
                    if p==0:
                        if m==1:
                            if i==1:first={}
                            first[i]=e[0],k
                        else:
                            f,k1=first[i]
                            z=np.log(e[0]/f)/np.log(k/k1) if ok(f) and ok(e[0]) else np.full(len(f),np.nan)
                            powers.append([run,L,times[i-1],t,*est(f),*est(e[0]),*est(z),*est(f/k1),*est(f/k1**2)])
prefix='run,L,m,k,probe,tau,'
save('correlations',prefix+'D,seD,T,seT,BLong,seLong,mixed,seMixed,ratio,seRatio,overlap,seOverlap',corr)
save('energies',prefix+'start,D,seD,T,seT,BLong,seLong,mixed,seMixed,TminusD,seDiff',slopes)
save('checks','run,L,m,channel,estimate,reference,z_equal,z_split',test)
save('exponents','run,L,start,end,E1,se1,E2,se2,z,seZ,E1_k,seSpeed,E1_k2,seQuadratic',powers)
save('warps',prefix+'deltaLong,seLong,deltaT,seT',warps)
save('diagnostics',prefix+'bracket,seBracket,scaledRatio,seRatio,meanEnergyCeiling,seCeiling',diagnostics)
print('max checks',np.max(abs(np.array(test)[:,-2:]),0))
fig,ax=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
c=np.array(corr);e=np.array(powers)
for run,marker in enumerate(['o','s']):
    s=c[(c[:,0]==run)&(c[:,1]==24)&(c[:,2]==1)&(c[:,4]==0)]
    for j,color,label in [(8,'#087a79','Transverse'),(10,'#b44e29','Longitudinal')]:
        ax[0].errorbar(s[:,5],s[:,j],s[:,j+1],color=color,marker=marker,mfc='white' if run else color,
                       label=label if not run else None,ls='none' if run else '-',ms=5)
    b=e[(e[:,0]==run)&(e[:,2]==2)]
    k=2*np.sin(np.pi/b[:,1])
    ax[1].errorbar(k,b[:,4],b[:,5],fmt=marker,color='#26395e',mfc='white' if run else '#26395e',
                   label='Repeat' if run else 'Primary')
    if run==0:
        q=np.linspace(.25,1,100)
        for power,color in [(1,'#b44e29'),(2,'#087a79')]:
            ax[1].plot(q,b[0,4]*q**power,color=color,ls='--',label=['','Linear','Quadratic'][power])
ax[0].set(xlabel='Imaginary time',ylabel='Loop correlation',title='Lowest momentum on the 24³ lattice')
ax[0].set_xscale('symlog',linthresh=.25)
ax[0].set_yscale('symlog',linthresh=.00025)
ax[0].set_xticks([0,.25,1,4,16,32],['0','0.25','1','4','16','32'])
ax[1].set(xlabel='Lattice momentum',ylabel='Electric effective energy',title='First harmonic, time window 2 to 4')
for a in ax:
    a.grid(alpha=.18)
    a.legend(frameon=False,fontsize=9)
    a.spines[['right','top']].set_visible(False)
fig.savefig(root/'phase266/spectrum.png',dpi=155)
