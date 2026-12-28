"""Dwell phase, holding limit and direct fixed-size separation check."""
from phase278base import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
s=read('scan')
d=read('dwell')
r=read('fixed')
f=read('length')
assert len(r)==10
green,rust,grey='#006c79','#b44926','#52647a'
fig,(left,mid,right)=plt.subplots(1,3,figsize=(13,4.25),layout='constrained')
for p,b,name,col in [(0,0,'Held eigenstate',green),(0,1,'Bare string',rust),(1,0,'Link moves off',grey)]:
    a=s[(s['i']==0)&(s['pin']==p)&(s['bare']==b)&(s['penalty']==0)]
    left.plot(a['t'],a['phase'],label=name,color=col)
left.set(xlabel='Dwell time',ylabel='Unwrapped phase (radians)',title='Three rungs · two separations')
left.legend(frameon=False,fontsize=9)
for ax,p,title in [(mid,0,'Projected hold'),(right,1,'Link moves off')]:
    a=r[r['pin']==p]
    x=a['d']
    assert abs(a[-1]['contrast']-f[(f['L']==8)&(f['kind']==2)&(f['pin']==p)]['contrast'][0])<1e-8
    # Match both curves at d=2 only, predict d=3 through 6.
    ax.plot(x,2*a[0]['impliedA']*(1-1/x),'--',color=rust,label='Inverse distance')
    ax.plot(x,2*a[0]['impliedTension']*(x-1),':',color=grey,lw=2,label='Linear cost')
    ax.plot(x,a['contrast'],'o-',color=green,label='Eight rungs')
    ax.set(title=title,xticks=x,xlabel='Long separation d (edges)',ylabel='Four-site phase rate',ylim=(0,1.38*max(a['contrast'].max(),5*a[0]['contrast'])))
    ax.legend(frameon=False,fontsize=9,loc='upper left')
for ax in (left,mid,right):ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'dwell.png',dpi=145)
