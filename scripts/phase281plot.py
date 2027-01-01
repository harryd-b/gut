"""Spatial and boundary comparisons with fixed signed conventions."""
from phase281compare import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
links=read('links')
scores=read('scores')
teal='#00786f';red='#b74221';ink='#1c344b'
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False})
fig=plt.figure(figsize=(11,7.7),layout='constrained')
gs=fig.add_gridspec(2,2,height_ratios=[1,1.2])
a=fig.add_subplot(gs[0,:])
data=[t for t in links if caseof(t)==(9,2,5,1,0) and t['mode']=='total']
scale=max(abs(float(t['midpoint'])) for t in data)
for xx,yy in [([3,5],[-1,-1]),([4,4],[0,-1])]:
    a.plot(xx,yy,color='#c4d6e8',lw=24,zorder=0)
for t in data:
    i,j=int(t['a']),int(t['b'])
    z=float(t['midpoint'])
    a.plot([i//2,j//2],[-(i%2),-(j%2)],color='#bbc5ca' if abs(z)<1e-6 else teal if z>0 else red,
           lw=1.5+10*np.sqrt(abs(z)/scale),solid_capstyle='round')
for i in range(9):
    for y in range(2):
        hit=y==0 and i in [1,2,6,7]
        a.scatter(i,-y,facecolor=ink if hit else 'white',edgecolor=ink,s=88 if hit else 47,zorder=3)
    a.text(i,.22,str(i),ha='center')
a.text(4,-1.34,'Three test links outlined in blue',ha='center',weight='bold')
a.set(xlim=(-.45,8.45),ylim=(-1.8,.56))
a.axis('off')
a.set_title('Where the four-site curvature responds to holding at π/4',fontsize=15,weight='bold',loc='left')
a.legend(handles=[Line2D([],[],color=c,lw=4,label=t) for c,t in [(teal,'Positive'),(red,'Negative'),('#bbc5ca','Masked or zero')]]+
         [Line2D([],[],marker='o',ls='',color=ink,label='Charge positions')],ncol=4,frameon=False,loc='lower center',bbox_to_anchor=(.5,-.14))
def val(c,w):
    return float(next(t for t in scores if caseof(t)==c and float(t['weight'])==w)['total'])*1e6
b=fig.add_subplot(gs[1,0])
c=fig.add_subplot(gs[1,1])
for w,col,title in [(0,teal,'Link moves off'),(1,red,'Projected hold')]:
    b.plot([0,1,2],[val((5+2*i,2,3,i,0),w) for i in range(3)],'o-',color=col,label=title)
    vals=[val((9,2,d,(7-d)//2,0),w) for d in range(3,7)]
    c.plot(range(3,7),vals,'o-',color=col)
    c.plot(range(3,7),[vals[0]*24/(d*(d*d-1)) for d in range(3,7)],'--',color=col)
for ax in [b,c]:
    ax.axhline(0,color=ink,lw=.8)
    ax.grid(axis='y',alpha=.15)
    ax.set_ylabel('Curvature at π/4  (× 10⁻⁶)')
b.set_xticks([0,1,2]);b.set_xlabel('Spare columns at each end')
b.set_title('Fixed separation across three strips')
b.legend(frameon=False,loc='center right')
c.set_xticks([3,4,5,6]);c.set_xlabel('Separation d on the nine-column strip')
c.set_title('Solid measured · dashed inverse-distance')
fig.savefig(root/'spatial.png',dpi=150)
