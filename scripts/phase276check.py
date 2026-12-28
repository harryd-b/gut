"""Cross-check clocks, charged sectors and signed phase transfer."""
from phase276base import read,root,save
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
a=read('held')
t=read('thermal')
c=read('charged')
s=read('scaling')
swap=read('swap')
assert len(a)==34 and len(c)==16 and len(t)==60
assert max(a['krylovError'])<1e-7
for x in [a,t,c]:
    assert np.all(x['t05']<=x['t20']) and np.all(x['t20']<=x['t50'])
    print('grid error',max(x['gridError']),'missing absolute',sum(np.isnan(x['tAbs'])))
for j in [1,2,3]:
    assert np.ptp(s['phase'][s['end']==j])<1e-12
for j in range(1,6):
    r=a[(a['L']==3)&(a['end']==j)&(a['field']==1)][0]
    v=t[(t['L']==3)&(t['end']==j)]
    np.testing.assert_allclose(v['odd'],r['odd'],atol=1e-10)
rows=[]
for L in [3,5,0]:
    for field in [1,2]:
        r=a[(a['L']==L)&(a['field']==field)]
        for k,key in enumerate(['t05','t20','t50','tAbs','tShort']):
            y=r[key]
            if np.isnan(y).any():continue
            u=r['d']
            inv=y@u/(u@u)
            phase=r['odd']*y
            rms=np.linalg.norm(y-u*inv)/np.linalg.norm(y)
            rows.append([L,field,k,1/inv,rms,min(phase),max(phase),min(abs(phase)),max(abs(phase))])
            if L==5 and k==1:print(rows[-1])
save('transfer','L,field,clock,speed,relativeError,minPhase,maxPhase,minAbs,maxAbs',rows)
fig,axes=plt.subplots(1,3,figsize=(13,4.2),layout='constrained')
green='#006c79';red='#b44926';grey='#52647a'
r=a[(a['L']==5)&(a['field']==1)]
for parity,color,name in [(0,green,'Same leg'),(1,red,'Opposite leg')]:
    p=r[r['end']%2==parity]
    axes[0].plot(p['d'],p['t20'],'o-',label=name,color=color)
    axes[1].plot(p['d'],1000*p['phase'],'o-',label=name,color=color)
axes[0].set(title='Charge response · five rungs',xlabel='Graph distance',ylabel='First 20% crossing',xticks=range(1,6))
axes[0].legend(frameon=False,fontsize=9)
axes[1].axhline(0,color=grey,lw=.8)
axes[1].set(title='Held phase · five rungs',xlabel='Graph distance',ylabel='Signed phase (milliradians)',xticks=range(1,6))
j=(t['L']==2)&(t['g']==1)&(t['step']==1)&(t['end']==1)
for x,col,name,color in [(t,'phase','Common Gibbs state',green),(t,'equalMassPhase','Equal sector weights',grey),(swap,'swappedPhase','Swapped weights',red)]:
    axes[2].plot(t['beta'][j],x[col][j]*1000,'o-',label=name,color=color)
axes[2].set(title='Sector choice · square edge',xlabel='Inverse temperature β',ylabel='Modular phase (milliradians)',xticks=[.5,1,2])
axes[2].legend(frameon=False,fontsize=8,loc='lower right')
for ax in axes:ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'phase.png',dpi=145)
