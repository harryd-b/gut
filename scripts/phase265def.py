"""Discrete Stokes control and conditional synchronization holonomies."""
import numpy as np
from phase265 import read,save

def delta(a,j):
    return np.roll(a,-1,axis=j)-a

def diagnostics(X,Y):
    div=delta(X,0)+delta(Y,1)
    k=abs(np.exp(2j*np.pi*np.fft.fftfreq(len(X)))-1)**2
    lap=k[:,None]+k
    lap[0,0]=np.inf
    power=np.mean(X**2+Y**2)
    longitudinal=np.sum(abs(np.fft.fft2(div))**2/lap)/div.size**2
    return [np.sqrt(np.mean(div**2)),longitudinal,power,longitudinal/power]

rows=[]
for L in [6,8,12,16,24,48]:
    for freq in ([1,5,7] if L==24 else [1]):
        x,y=np.indices((L,L))
        k=2*np.pi/L
        for amplitude in [0,.125,.25,.5]:
            T=amplitude*np.sin(k*freq*x)
            assert np.max(abs(delta(T,0)))<1
            # A_z=cos(k(y-t)), c=1. Each z edge integral is exact.
            # Face yz is at fixed t, zx includes the F_tz temporal ribbon.
            A=np.cos(k*(y-T))
            X=delta(A,1)
            Y=-delta(A,0)
            missing=diagnostics(X,0*Y)
            full=diagnostics(X,Y)
            nonlinear=diagnostics(np.sin(X),np.sin(Y))
            assert full[0]<1e-12 and full[-1]<1e-24
            if amplitude>0:assert missing[-1]>0
            rows.append([L,freq,amplitude,*missing,*full,*nonlinear])
save('pullback','L,freq,amplitude,'+','.join(s+'_'+p for s in ('omitted','full','sine')
     for p in ('div_rms','long_power','power','fraction')),rows)

# Independent arbitrary periodic 4D connection and exterior derivative check.
rng=np.random.default_rng(265)
out=[]
for L in [4,6,8]:
    a=rng.normal(size=(4,L,L,L,L))
    chi=rng.normal(size=a.shape[1:])
    def curl(a):
        return np.array([[delta(a[j],i)-delta(a[i],j) for j in range(4)] for i in range(4)])
    F=curl(a)
    err=np.max(abs(curl(a+np.array([delta(chi,i) for i in range(4)]))-F))
    for i,j,l in [(0,1,2),(0,1,3),(0,2,3),(1,2,3)]:
        def defect(B):
            return np.max(abs(delta(B[j,l],i)+delta(B[l,i],j)+delta(B[i,j],l)))
        assert defect(F)<1e-12 and err<1e-12
        out.append([L,i,j,l,err,defect(F),defect(np.sin(F))])
save('bianchi','L,i,j,k,gauge_error,linear_error,sine_defect',out)

# Stationary synchronization toy metric ds^2=-(dt+a)^2+dx^2 (unit edges).
# The two paths cross the same square by x,y and y,x respectively.
scan=read('../phase264/adaptive')
omega=scan[scan[:,2].argmax(),0]
assert abs(omega-1.4)<.002
L=24
x,y=np.indices((L,L))
chi=.15*np.sin(2*np.pi*(x+2*y)/L)
zero=np.zeros_like(chi)
controls=[(0,0.,delta(chi,0),delta(chi,1)),(1,.125,zero,zero+.125)]
for b in [-.25,-.125,0,.125,.25]:
    controls.append((2,b,zero,b*np.sin(2*np.pi*x/L)))
loops=[]
for kind,b,ax,ay in controls:
    def flux(u,v):
        return delta(v,0)-delta(u,1)
    H=flux(ax,ay)
    H2=flux(ax+delta(chi,0),ay+delta(chi,1))
    assert np.max(abs(H-H2))<1e-13
    assert np.max(abs(ax)+abs(ay))<1
    if kind<2:assert np.max(abs(H))<1e-13
    for side in [1,2,4,8]:
        h=H[:side,:side].sum()
        p=ax[:side,0].sum()+ay[side,:side].sum()
        q=ay[0,:side].sum()+ax[:side,side].sum()
        dt=(2*side-p)-(2*side-q)
        assert abs(dt+h)<1e-12
        assert abs(flux(ay.T,ax.T)[:side,:side].sum()+h)<1e-12
        loops.append([kind,b,side,h,ay[0].sum(),dt,omega*dt,omega*(-2*h),omega*2*side])
save('phases','kind,b,side,h,period_y,time_difference,two_arm_phase,counter_phase,reference_phase',loops)
print('max Bianchi error',np.max(np.array(out)[:,5]))
print('control',np.array(rows)[15])
print('example',loops[-4:])
