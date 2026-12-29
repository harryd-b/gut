"""Energy circulation, independent centres, harmonic overlap and coherent flux."""
from phase304 import np,out,save,state,csv
from scipy.integrate import cumulative_simpson
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(tag):
    return np.load(out/(tag+'.npy'))

names=['long16','long24','long32','tight','balanced16','balanced24','extended','extended24','repeat']
names+=['angle'+str(i) for i in range(8)]+['g0','g25','g75','k2','k3','k5','k6']
summaries=[];blocks=[];sample=[]
for name in names:
    a=load(name)
    t,q,v,X,W,C,R,P,E,J,nu,mode=a.T
    C=C-C[0]
    circulation=cumulative_simpson(J,x=t,initial=0)
    assert min(R)>.9 and np.ptp(E)/E[0]<5e-5 and abs(P[0])<1e-12
    if name.startswith('balanced'):
        assert abs(J[0])<1e-12
    summaries.append(dict(name=name,end=t[-1],Q=q[-1],crossing=X[-1],winding=W[-1],energyCentre=C[-1],
         minConcentration=min(R),launchP=P[0],Pdrift=max(abs(P-P[0])),energyRange=np.ptp(E)/E[0],
         launchCurrent=J[0],circulation=circulation[-1],energy=E[0],lapseRange=np.ptp(nu)))
    for i in range(0,len(a)-1,3520):
        j=i+3520
        block=lambda z:(z[j]-z[i])/440
        blocks.append(dict(name=name,start=t[i],Qspeed=block(q),Wspeed=block(W),Xspeed=block(X),
                    Cspeed=block(C),netCurrent=block(circulation),velocityChange=v[j]-v[i]))
    if t[-1]>440:
        for i in range(0,len(t),80):
            sample.append(dict(name=name,t=t[i],Q=q[i],crossing=X[i],winding=W[i],energyCentre=C[i],
                circulation=circulation[i],momentum=P[i],lapse=nu[i]))
save('runs',summaries);save('windows',blocks);save('paths',sample)
assert abs(load('repeat')[3520,1]+.00078163309859)<1e-10
for i in range(8):
    assert max(abs(load('angle'+str(i))[:,1]+load('angle'+str((-i)%8))[:,1]))<1e-9

# Analyse initial velocity harmonics in the real Fourier basis on the loop.
x,F,L,T,B,M=state(64,.05)
N=np.exp(L)
win=np.cos(np.pi*np.clip(x,-2,2)/4)**4
p=.12*win*(np.sin(4*x)+np.cos(4*x))
p-=win*(p@T)/(win@T)
m=np.arange(1,81)
basis=m[:,None]*np.pi*x/16
odd=((np.sin(basis)@p)/len(x)*2)[:,None]*np.sin(basis)
even=np.vstack((np.full(len(x),p.mean()),((np.cos(basis)@p)/len(x)*2)[:,None]*np.cos(basis)))
acceleration=(odd*(N*B))@even.T/(64*M)
exact=(N*B)@(p*p)/(128*M)
assert abs(acceleration.sum()-exact)<1e-6*abs(exact)
pairs=[dict(sine=int(i+1),cosine=int(j),acceleration=acceleration[i,j],total=exact)
       for i,j in zip(*np.unravel_index(np.argsort(-abs(acceleration).ravel())[:25],acceleration.shape))]
save('harmonics',pairs)
print(pairs[:3],acceleration.sum(),exact)

with (out/'flux.csv').open() as f:
    data=list(csv.DictReader(f))
def choices(h,r,width):
    return [s for s in data if float(s['h'])==h and float(s['R'])==r and
            float(s['width'])==width and int(s['stride'])==1]
for width in (.04,.08):
    ratios=np.array([float(s['ratio']) for s in choices(.01,80,width)])
    assert np.allclose(ratios[:2],-ratios[2:],atol=1e-14)
    print(width,ratios)

fig,axes=plt.subplots(2,2,figsize=(11,6.7),layout='constrained')
blue,red,gray='#005e73','#ba4b21','#74808a'
ax=axes[0,0]
a=load('tight')
for j,label,col,style in [(1,'Projection',blue,'-'),(4,'Winding',gray,':'),(5,'Energy centre',red,'--')]:
    ax.plot(a[::40,0],a[::40,j]-a[0,j],style,color=col,label=label)
ax.plot(a[:,0],cumulative_simpson(a[:,9],x=a[:,0],initial=0),color='#81508c',label='Integrated current')
ax.set(title='Centres and energy transport',xlabel='Time',ylabel='Model length')
ax=axes[0,1]
for tag,col in [('extended',gray),('extended24',blue),('balanced24',red)]:
    z=[b for b in blocks if b['name']==tag]
    ax.plot([b['start']+220 for b in z],[1e6*b['Qspeed'] for b in z],'.-',color=col,
            label={'extended':'Grid 16','extended24':'Grid 24','balanced24':'Balanced launch'}[tag])
ax.set(title='Average velocity in 440-unit windows',xlabel='Time',ylabel='Velocity × 10⁶')
ax=axes[1,0]
angles=np.arange(8)*45
q=np.array([load('angle'+str(i))[-1,1] for i in range(8)])
ax.plot(angles,q*1e3,'o-',color=blue,label='At time 440')
ax.plot(angles,-.8*np.sin(2*np.deg2rad(angles)),'--',color=gray,label='Scaled sine of twice the angle')
ax.set(title='Spatial phase of the initial pulse',xlabel='Angle (degrees)',ylabel='Projection × 1000',xticks=angles)
ax=axes[1,1]
theta=np.linspace(0,360,361)
for width,col in [(.04,blue),(.08,red)]:
    s=choices(.01,80,width)[0]
    ax.plot(theta,100*float(s['maxRatio'])*np.cos(np.deg2rad(theta)+float(s['phaseLag'])),
        color=col,label='Width '+str(width))
ax.set(title='Maxwell flux from the driven multipoles',xlabel='Relative drive phase (degrees)',
       ylabel='Axial momentum / energy (%)',xticks=[0,90,180,270,360])
for ax in axes.flat:
    ax.legend(fontsize=8,frameon=False)
    ax.grid(alpha=.15)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'centres.png',dpi=155)
