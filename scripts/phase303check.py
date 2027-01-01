"""Parity, displacement, momentum and angular selection diagnostics."""
from phase303 import out,np,save
from scipy.integrate import cumulative_simpson
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def load(tag,n):
    return np.load(out/f'{tag}{n}.npy')
def rms(y):
    return np.sqrt(np.mean(y*y))
def integ(y):
    return cumulative_simpson(y,dx=1/16,initial=0)

def split(a,scale):
    i=6 if scale==1 else 14
    t=a[:,0]
    q,v,p,e=a[:,i:i+4].T
    qm,vm,pm,em=a[:,i+4:i+8].T
    odd=(q-qm)/2-t*(v[0]-vm[0])/2
    even=(q+qm)/2-t*(v[0]+vm[0])/2
    oddv=(v-vm)/2-(v[0]-vm[0])/2
    evenv=(v+vm)/2-(v[0]+vm[0])/2
    v2=scale**2*a[:,2]
    v3=scale**3*a[:,3:6].sum(1)
    return t,q,qm,v,odd,even,oddv,evenv,v2,v3,integ(v2),integ(v3)

def measure(tag,n,scale):
    a=load(tag,n)
    t,q,qm,v,odd,even,oddv,evenv,v2,v3,q2,q3=split(a,scale)
    i=6 if scale==1 else 14
    assert np.isfinite(a).all()
    for stop in (110,440):
        if stop>t[-1]:
            continue
        j=stop*16
        test=(t>=40)&(t<=stop)
        base=v[0]*t+q2
        pred=base+q3
        r=v-v[0]
        drift=max(max(abs(a[:j+1,k]-a[0,k])) for k in (i+2,i+6))
        errE=max(max(abs(a[:j+1,k]/a[0,k]-1)) for k in (i+3,i+7))
        info=dict(case=tag,n=n,scale=scale,end=stop,launch=v[0],Q=q[j],minus=qm[j],quadratic=base[j],
            cubic=pred[j],predictedMinus=t[j]*a[0,i+5]+q2[j]-q3[j],oddQ=odd[j],predictedOdd=q3[j],
            evenQ=even[j],predictedEven=q2[j],directSecond=a[j,1]*scale**2,
            RMS=rms(r[test]),error2=rms((r-v2)[test]),error3=rms((r-v2-v3)[test]),
            oddRMS=rms(oddv[test]),oddError=rms((oddv-v3)[test]),oddPeak=max(abs(oddv[test])),
            evenError=rms((evenv-v2)[test]),momentumDriftV=drift,relativeEnergyDrift=errE)
        metrics.append(info)
        assert errE<1e-5
        if scale==1:
            print(tag,n,stop,*['%.5g'%info[key] for key in ('Q','quadratic','cubic','oddQ','predictedOdd','error2','error3','oddRMS','oddError','momentumDriftV')])
    for start in range(0,int(t[-1]),110):
        j=start*16
        k=j+1760
        delta=lambda x:x[k]-x[j]
        blocks.append(dict(case=tag,n=n,scale=scale,start=start,change=delta(q),minusChange=delta(qm),
                      mean=delta(q)/110,meanRecoil=delta(q)/110-v[0],odd=delta(odd),even=delta(even),
                      forecast=delta(pred),netImpulsePerMass=delta(v)))
    if n==32 and scale==1:
        for j in range(0,len(t),8):
            traces.append(dict(case=tag,t=t[j],Q=q[j],minus=qm[j],odd=odd[j],oddPrediction=q3[j],
                               second=base[j],third=pred[j],velocity=v[j],predictedVelocity=v[0]+v2[j]+v3[j]))

metrics=[];blocks=[];traces=[]
for tag in ('main','short','flat','core'):
    for n in ([16,32,48,64] if tag=='main' else [16,32,48] if tag=='short' else [16,32]):
        for scale in (1,.5):
            measure(tag,n,scale)
save('metrics',metrics)
save('blocks',blocks)
save('traces',traces)
a=load('main',16)[:1761]
rev=load('reverse',16)
mir=load('mirror',16)
checks=[]
for i in [6,14]:
    dq=max(abs(a[:,i]-rev[:,i+4]))
    dv=max(abs(a[:,i+1]+rev[:,i+5]))
    dm=max(abs(a[:,i]+mir[:,i]))
    checks.append(dict(scale=1 if i==6 else .5,reverseQ=dq,reverseV=dv,mirrorQ=dm))
    assert max(dq,dv,dm)<1e-9
save('symmetry',checks)
# Common outgoing Maxwell sector of Phases 295 and 296, m=0.
u,w=np.polynomial.legendre.leggauss(64)
modes=np.array([np.sqrt(1-u*u),3*u*np.sqrt(1-u*u)])
modes/=np.sqrt((modes**2)@w)[:,None]
kernel=(modes*(w*u))@modes.T
assert np.allclose(kernel,[[0,1/np.sqrt(5)],[1/np.sqrt(5),0]],atol=1e-13)
save('angular',[dict(phasePi=f,ratio=(abs(modes[0]+np.exp(1j*np.pi*f)*modes[1])**2@(w*u))/2)
                for f in [0,.25,.5,.75,1]])
fig,axes=plt.subplots(2,2,figsize=(11,6.6),layout='constrained')
blue,red,gray='#005e73','#c14920','#7a8994'
for ax,tag,title in zip(axes.flat,['main','short','main','core'],
        ['Reference loop, length 32','Short loop, length 24','Sign-dependent displacement','Pulse inside the core']):
    t,q,qm,v,odd,even,oddv,evenv,v2,v3,q2,q3=split(load(tag,32),1)
    if ax is axes[1,0]:
        ax.plot(t,1e6*odd,color=blue,label='Measured')
        ax.plot(t,1e6*q3,'--',color=red,label='Cubic term')
    else:
        ax.plot(t,1e6*q,color=blue,label='Measured')
        ax.plot(t,1e6*(t*v[0]+q2),color=gray,lw=1,label='Quadratic')
        ax.plot(t,1e6*(t*v[0]+q2+q3),'--',color=red,lw=1.2,label='Cubic')
    ax.set(title=title,xlabel='Time',ylabel='Displacement × 10⁶')
    ax.legend(frameon=False,fontsize=8,ncol=3)
    ax.grid(alpha=.15)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'cubic.png',dpi=155)
