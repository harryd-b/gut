"""Compare squared energies and test a single bilinear static interaction."""
from phase272base import read,save,root
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

a=read('modes')
b=read('higher')
c=read('controls')
p=read('profiles')[0]
for t in [a,b,c]:assert np.max(t['residual'])<1e-8
minus=np.array([p['V1'],p['V2'],p['V3']])
plus=c['connectedE'][c['caps']==1]
print('same and opposite increment sum',np.diff(plus+minus))
print('even and odd components',(plus+minus)/2,(plus-minus)/2)
components=[]
for step,like,opposite in [(0,c['connectedK'][c['caps']==1],np.array(list(read('profiles')[2])[2:5])),(1,plus,minus)]:
    even=(like+opposite)/2
    odd=(like-opposite)/2
    R=np.diff(odd)[0]/np.diff(odd)[1]
    print('charge odd',step,odd,R,2*(R-2))
    for d in range(3):
        components.append([step,d+1,like[d],opposite[d],even[d],odd[d],R])
save('components','step,d,like,opposite,even,odd,oddRatio',components)
assert abs(c['E'][0]-a['E'][a['L']==4][0])<1e-9
a=a[a['g']==1]
u=a[a['m']==0]
f=a[a['m']==1]
def k(t):return 2*np.sin(np.pi*t['m']/t['L'])
v2=(f['gap']**2-u['gap']**2)/k(f)**2
slope=v2.mean()
rows=[]
for row in np.r_[f,b]:
    z=u[u['L']==row['L']][0]
    assert abs(z['E']-row['E'])<1e-9
    x=k(row)
    y=row['gap']
    pred=np.sqrt(z['gap']**2+slope*x*x)
    rows.append([row['L'],row['m'],x,y,y/x,(y*y-z['gap']**2)/x**2,pred,y-pred])
save('comparison','L,m,k,gap,ratio,slope,prediction,error',rows)
print('mean slope',slope,np.array(rows))
fig,(left,right)=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
green='#00766f';red='#ae4226';grey='#53647b'
d=np.arange(1,4)
bare=np.array([minus[0],minus[0]+2*(minus[2]-minus[0])/3,minus[2]])
left.plot(d,bare*1000,'--',color=grey,label='Graph Coulomb through endpoints')
left.plot(d,minus*1000,'o-',color=green,label='Opposite charges')
left.plot(d,plus*1000,'s-',color=red,label='Like charges')
left.axhline(0,lw=.7,color=grey)
left.set(xticks=d,xlabel='Graph distance',ylabel='1,000 × connected energy',title='Open cube',ylim=(-5.8,2.8))
left.legend(frameon=False,fontsize=9)
x=np.linspace(0,2,150)
right.plot(x*x,np.mean(u['gap']**2)+slope*x*x,'--',color=grey,label='Gapped comparison')
for t,marker,color,label in [(u,'x',grey,'Uniform'),(f,'o',green,'First momentum'),(b,'s',red,'Second momentum')]:
    right.scatter(k(t)**2,t['gap']**2,marker=marker,color=color,label=label,zorder=4)

right.set(xlabel='Squared lattice momentum',ylabel='Squared excitation energy',title='Two-leg ladders',ylim=(0,2.85))
right.legend(frameon=False,fontsize=9)
for ax in [left,right]:
    ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'comparison.png',dpi=150)
