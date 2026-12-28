"""Transfer the independently measured information derivative without refitting."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]/'data'
def read(name):
    return np.loadtxt(root/(name+'.csv'),skiprows=1,delimiter=',')
def save(name,header,rows):
    np.savetxt(root/'phase267'/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.12g')

der=read('phase267/derivatives')
obs=read('phase262/pairs')
proj=read('phase267/projected')
modes=read('phase267/stiffness')
pairs=read('phase267/pairs')
fit=read('phase267/shapes')
static=[];dynamic=[]
for row in der:
    L=int(row[0]);h=row[1];b,se=row[-2:]
    p=(2*np.sin(np.pi*np.arange(L)/L))**2
    lap=p[:,None,None]+p[None,:,None]+p[None,None,:]
    lap[0,0,0]=np.inf
    G=np.fft.ifftn(1/lap).real[0,0]
    for r in obs[obs[:,0]==L]:
        d=int(r[1])
        shape=G[1]-G[d]+(d*d-1)/(2*L**3)
        static.append([L,h,d,r[2],r[3],b*shape,se*shape,(r[2]-b*shape)/np.hypot(r[3],se*shape)])
    for y in proj[(proj[:,0]==L)&(proj[:,1]>0)&np.isfinite(proj[:,-2])]:
        u,T,m,k=y[1:5]
        ref=proj[(proj[:,0]==L)&(proj[:,1]==0)&(proj[:,2]==T)&(proj[:,3]==m)][0]
        v=1/modes[modes[:,0]==L,3][0]
        w0=.35*k*k
        def predicted(g):
            w=np.sqrt(w0*w0+.7*v*g*u*k*k)
            def f(t):
                return np.cosh(w*t)+w0/w*np.sinh(w*t)
            return np.log(f(T/2)/f(T/2-2))/2-w0
        delta=y[-2]-ref[-2]
        err=np.hypot(y[-1],ref[-1])
        dynamic.append([L,h,u,T,m,delta,err,predicted(b),(predicted(b+se)-predicted(b-se))/2])
save('static_test','L,h,d,data,se,prediction,seFromSlope,pull',static)
save('dynamic_test','L,h,u,T,m,shift,se,prediction,seFromSlope',dynamic)
s=np.array(static);print(s[(s[:,1]==.05)&(s[:,2]==s[:,0]/2)])
print(np.array(dynamic)[:4])

fig,axes=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
ax=axes[0]
p=pairs[pairs[:,0]==24]
f=fit[(fit[:,0]==24)&(fit[:,1]==0)][0]
for code,label,color in [(0,'Fit, 2 to 6','#233e64'),(1,'Held out, 6 to 12','#007d71')]:
    a=p[p[:,5]==code]
    ax.scatter(a[:,8],a[:,6],s=15,color=color,alpha=.72,label=label)
x=np.linspace(p[:,8].min(),p[:,8].max())
ax.plot(x,f[4]-f[5]*x,c='#b84622',lw=1.6,label='Periodic Coulomb')
ax.set(title='Pair cost on the 24³ lattice',xlabel='Periodic Green function',ylabel='Information cost (nats)')
ax.legend(frameon=False,fontsize=9)
ax=axes[1]
for j,(label,c) in enumerate(zip(['Fixed winding cost','Flux covariance','Winding variance','Pair cost'],
                               ['#233e64','#007d71','#955394','#b84622'])):
    ax.errorbar(np.arange(2)+(j-1.5)*.12,modes[-2:,1+2*j],modes[-2:,2+2*j],fmt='o',capsize=3,label=label,color=c)
ax.set_xticks([0,1],['16³','24³'])
ax.set(title='Four stiffness estimates',ylabel='Information stiffness',xlabel='Periodic lattice',xlim=(-.48,1.48),ylim=(1.61,1.81))
ax.legend(ncol=2,frameon=False,fontsize=8,loc='upper center')
for ax in axes:
    ax.grid(alpha=.15)
    ax.spines[['right','top']].set_visible(False)
fig.savefig(root/'phase267'/'information.png',dpi=135)
