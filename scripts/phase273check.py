"""Hold out the entire opposite leg. Check sector and spectral diagnostics."""
from phase273base import strip,save,read,root
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

a=read('strip',root)
b=read('bands',root)
assert len(a)==22 and len(b)==304
assert max(a['residual'])<1e-8 and max(b['residual'])<1e-7
I=np.eye(10)
D=np.array([I[i]-I[j] for i,j in strip()[0]])
L=D.T@D
G=np.linalg.pinv(L)
assert np.linalg.norm(L@G-I+0.1)<1e-10
nodes=np.arange(1,10)
train=nodes%2==0
x=G[0,1:]
def profile(col):
    data={(int(t['end']),int(t['sign'])):t[col] for t in a}
    def pair(j,s):
        single=2*min(j//2,4-j//2)
        return data[j,s]-data[0,0]-data[single,0]+data[-1,0]
    like=np.array([pair(j,1) for j in nodes])
    unlike=np.array([pair(j,-1) for j in nodes])
    even=(like+unlike)/2
    odd=(like-unlike)/2
    return even,odd
rows=[]
boundary=[]
for mu in [0,.25,1,4]:
    kernel=G if not mu else np.linalg.inv(L+mu*I)
    delta=kernel[0,::2]-kernel[0,1::2]
    np.testing.assert_allclose(delta[-2]/delta[-1],3+mu,atol=1e-9)
for step,col in enumerate(['fastK','k','E']):
    even,odd=profile(col)
    delta=odd[1::2]-odd[2::2]
    implied=[(delta[j-1]+delta[j+1])/delta[j]-4 for j in [1,2]]
    implied.append(delta[-2]/delta[-1]-3)
    boundary.append([step,*delta,*implied])
    print('boundary',col,delta,implied)
    slope,offset=np.polyfit(x[train],odd[train],1)
    pred=offset+slope*x
    for mask in [train,~train]:
        rms=lambda y:np.sqrt(np.mean(y[mask]**2))
        print(col,mask.sum(),slope,offset,rms(pred-odd),rms(odd[train].mean()-odd),rms(odd))
    rows.extend(zip([step]*9,nodes,nodes//2,nodes%2,x,even,odd,pred,odd-pred))
save('profiles','case,end,column,leg,green,even,odd,prediction,error',rows)
save('boundary','case,D1,D2,D3,D4,mu2,mu3,mu4',boundary)
print(np.array(rows[-9:])[:,[1,4,5,6,7]].round(7))
t=b[(b['L']==3)&(b['step']==1)&(b['m']==1)]
low=t[t['rank']==0]
assert np.all(low['previousRank'][1:]==0)
print('minimum matching',min(low['overlap'][1:]))
print('lowest gaps',[(m,min(b['gap'][(b['step']==1)&(b['m']==m)])) for m in [0,1]])
print('decoupled product',max((b['flux']*b['orientation'])[b['step']==0]))
fig,axs=plt.subplots(1,3,figsize=(13,4.2),layout='constrained')
green='#006c79';rust='#b44926'
for leg,ax,title in [(0,axs[0],'Same leg · fit'),(1,axs[1],'Opposite leg · prediction')]:
    use=nodes%2==leg
    j=nodes[use]//2
    ax.plot(j,odd[use]*1000,'o-',color=green,label='Charge odd')
    ax.plot(j,pred[use]*1000,'--',color='#52647a',label='Graph Coulomb')
    ax.plot(j,even[use]*1000,'s-',color=rust,label='Charge even')
    ax.set(xticks=j,title=title,xlabel='Steps along strip')
    ax.axhline(0,color='#818892',lw=.6)
    ax.legend(frameon=False,fontsize=8)
axs[0].set_ylabel('1,000 × connected energy')
ax=axs[2]
ax.plot(low['g'],low['flux'],'o-',color=green,label='Rung flux')
ax.plot(low['g'],low['orientation'],'s-',color=rust,label='Face orientation')
ax.set(xlabel='Flip rate g',title='First momentum · three cells',ylabel='Power in lowest odd level',ylim=(0,1.05),xscale='log',xticks=[.25,.5,1,2,4],xticklabels=['¼','½','1','2','4'])
ax.legend(frameon=False,fontsize=8)
for ax in axs:ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'response.png',dpi=140)
