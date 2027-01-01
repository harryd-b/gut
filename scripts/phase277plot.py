"""Show absolute fringe probabilities, launch controls and a calibrated phase test."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase277base import read,root
import numpy as np
fig,(left,mid,right)=plt.subplots(1,3,figsize=(13,4.2),layout='constrained')
green='#006c79';red='#b44926';slate='#53607a'
f=read('echo')
v=f[(f['L']==3)&(f['end']==5)&(f['a']==0)&(f['b']==1)&(f['step']==1)&(f['t']==2)&(f['protocol']==0)]
x=np.linspace(0,2*np.pi,300)
for detector,label,c in [(0,'Exact return',green),(1,'Any final spin',red)]:
    a=v[v['detector']==detector][0]
    left.plot(x/np.pi,1e6*a['mean']*(1+a['visibility']*np.cos(x+a['phase'])),color=c,label=label)
    left.scatter(np.arange(4)/2,[1e6*a[key] for key in ['p0','p90','p180','p270']],color=c,s=22)
left.set(title='Three rungs · routes 0 and 1',xlabel='Applied phase / π',ylabel='Returns per million trials',xticks=[0,.5,1,1.5,2],ylim=(0,72))
left.legend(frameon=False,fontsize=9,loc='upper center',ncol=2,handlelength=1)
s=read('mirror')
s=s[(s['step']==1)&(s['t']==2)]
for name,label,c in [('source','One corner',green),('reversed','Reversed',red),('balanced','Balanced',slate)]:
    mid.plot(s['L'],s[name],marker='o',label=label,color=c)
mid.set(title='Mirror routes · launch control',xlabel='Rungs',ylabel='Phase (radians)',xticks=[2,3,4,5],ylim=(-.115,.17))
mid.legend(frameon=False,fontsize=8,ncol=3,handlelength=1,columnspacing=.6)
t=read('calibration')
for end,label,c in [(5,'Same endpoints',green),(3,'Different endpoints',red)]:
    a=t[(t['step']==1)&(t['t']==2)&(t['secondEnd']==end)]
    right.plot(a['kick'],a['shift'],'o-',color=c,label=label)
right.set(title='Three rungs · phase sensitivity',xlabel='Applied charge phase (radians)',ylabel='Fringe shift (radians)',xticks=[-.5,0,.5],ylim=(-.56,.83))
right.legend(frameon=False,fontsize=9,loc='upper right')
for ax in [left,mid,right]:ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'interference.png',dpi=140)
