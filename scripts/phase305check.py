"""Post-scan outgoing mode check, consistency assertions and summary figure."""
from phase305pole import np,solve,match,save
from phase305 import out
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',').view(np.recarray)

d=read('dispersion');live=d[d.g>0];flat=d[d.g==0]
assert max(abs(flat.inv-1))<1e-7 and max(abs(d.group-d.v))<1e-6
m=read('masses')
assert max(abs(m.E[:8]-m.E[8:]))<1e-7 and max(abs(m.virial))<1e-7
vec=read('vectorMotion')
assert max(abs(vec.invariant-1))<1e-7 and max(abs(vec.v-vec.group))<1e-6
free=read('free')
assert max(abs(free.error[free.n==64]))<.0002
p=read('resonance')
p=p[p.n==128]
assert np.allclose(live.v,p.v)
tr=read('timeseries')
extra=[];fits=[];s=None
for i in range(11):
    v=i/20
    s=solve(v,.05,s)
    if i<8 or i==9:
        continue
    guess={8:.91-.0002j,10:.837-.002j}[i]
    for H,n in [(16,32),(16,64),(20,64),(16,128)]:
        w,err=match(s,v,H,n)(guess)
        assert err<1e-6 and 0< -w.imag<.01 and p.frequency[i]<w.real<np.sqrt(1-v*v)
        extra.append(dict(v=v,H=H,n=n,frequency=w.real,decay=-w.imag,residual=err))
    # No nonlinear frequency adjustment. Fit amplitudes, constant and drift only.
    a=tr[(tr.v==v)&(tr.t>=30)&(tr.t<=130)]
    t=a.t-30
    f=np.exp((-p.decay[i]-1j*p.frequency[i])*t)
    b=np.exp(-1j*w*t)
    for label,osc in [('tracked',[f]),('additional',[b]),('both',[f,b])]:
        D=np.column_stack([np.ones(len(t)),t]+[x for y in osc for x in (y.real,y.imag)])
        fit=D@np.linalg.lstsq(D,a.amplitude,rcond=None)[0]
        fits.append(dict(v=v,model=label,error=np.linalg.norm(fit-a.amplitude)/np.linalg.norm(a.amplitude)))
save('additional',extra);save('joint',fits)
print(fits)
fig,axes=plt.subplots(2,2,figsize=(11,6.6),layout='constrained')
blue,red,gray='#005e73','#ba4b21','#788494'
a,b,c,e=axes.flat
profiles=read('profiles')
for v,color in [(0,gray),(.4,blue),(.5,red)]:
    z=profiles[profiles.v==v]
    a.plot(z.x,z.fx,color=color,label=f'v = {v:g}')
a.set(title='Travelling winding profiles',xlabel='Distance from centre',ylabel='Angular gradient',xlim=(0,4))
turn=read('turn')
b.plot(live.P,live.E,'o-',color=blue,label='Live clock',ms=4)
b.plot(np.r_[live.P[-1],turn.P],np.r_[live.E[-1],turn.E],color=red,label='Continuation')
momentum=np.linspace(0,20)
b.plot(momentum,np.hypot(momentum,live.E[0]),'--',color=gray,label='Relativistic prediction')
b.set(title='Energy and momentum',xlabel='Momentum',ylabel='Energy')
c.plot(live.v,live.sr,'--',color=gray,label='Relativistic prediction')
c.plot(live.v,p.frequency/p.frequency[0],'o-',color=blue,ms=4,label='Tracked resonance')
c.plot(live.v,live.matterClock,color=red,label='Local clock')
c.set(title='Internal rates relative to rest',xlabel='Speed',ylabel='Rate ratio')
z=m[m.R==80]
e.plot(z.m,z.E,'o-',color=blue,label='Total winding energy')
e.plot(z.m,z.massTerm,'o-',color=red,label='Explicit vector mass term')
e.set(title='Flat three-dimensional winding',xlabel='Vector mass in fixed stiffness units',ylabel='Rest energy',ylim=(-.008,.21))
for ax in axes.flat:
    ax.legend(frameon=False,fontsize=8)
    ax.grid(alpha=.15)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'mass.png',dpi=155)
