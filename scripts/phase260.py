"""Population jackknife, static derivatives and a Gaussian projection control."""
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parents[1]/'data'/'phase260'
def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def jack(x):
    assert len(x)==16
    return np.vstack([x.sum(0),x.sum(0)-x])

def stat(x):
    return [x[0],np.sqrt(15)*np.std(x[1:])]

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,comments='',fmt='%.10g')

r=load('static')
prior=load('../phase259/pairs')
pairs=[]; y=[]; design=[]
for L in (4,6,8,10):
    for d in range(1,L//2+1):
        a=r[(r[:,0]==L)&(r[:,3]==d)]
        assert np.array_equal(a[:,1],np.arange(16))
        mass,total=jack(a[:,4:]).T
        slope=total/(2*mass)
        if d==1:
            ref=slope
            continue
        p,=prior[(prior[:,0]==L)&(prior[:,1]==.01)&(prior[:,2]==d)]
        diff=slope-ref
        pairs.append([L,d,p[4],*stat(diff),p[14]/.01,p[15]/.01])
        design.append(p[4:6])
        y.append(diff)
save('pairs','L,d,shape,deriv,se,prior_ratio,prior_se',pairs)
fits=[]
for i,x in enumerate(np.array(design).T):
    for limit in [2,3,4]:
        mask=np.array(pairs)[:,0]>=2*limit
        v=x[mask]
        obs=np.array(y)[mask]
        coef=v@obs/(v@v)
        fits.append([i,2*limit,*stat(coef),np.mean((obs[:,0]-coef[0]*v)**2)**.5])
save('staticfits','linear,minL,coef,se,rms',fits)
print(np.round(pairs,5),np.round(fits,5))
r=load('pop')
assert r.shape==(240,18)
modes=[]; powers=[]
for L in (16,24,32):
    k=2*np.sin(np.pi*np.arange(1,4)/L)
    for z,b in [(0,0),(.0025,0),(.0025,1),(.025,0),(.025,1)]:
        a=r[(r[:,0]==L)&(r[:,2]==z)&(r[:,3]==b)]
        assert np.array_equal(a[:,1],np.arange(16))
        x=jack(a[:,4:])
        ess=x[0,0]**2/(512*x[0,1])
        C=(x[:,2:]/x[:,:1]).reshape(17,3,4)
        with np.errstate(invalid='ignore'):
            m=-np.diff(np.log(C),axis=2)/4
            full=np.log(C[:,:,0]/C[:,:,2])/8
        for j in range(3):
            modes.append([L,z,b,ess,j+1,k[j],*C[0,j],*stat(full[:,j]),
                          *stat(m[:,j,0]),*stat(m[:,j,1]),*stat(m[:,j,2])])
        row=[L,z,b,ess,int(ess>=.1)]
        for j in (0,1):
            u=full[:,j:j+2]
            row.extend(stat(np.log(u[:,1]/u[:,0])/np.log(k[j+1]/k[j]))
                       if np.all(u>0) else [np.nan]*2)
        powers.append(row)
save('modes','L,z,resampled,ess,m,k,C0,C4,C8,C12,E08,se08,E04,se04,E48,se48,E812,se812',modes)
save('powers','L,z,resampled,ess,gate,p12,se12,p23,se23',powers)
print(np.round(powers,4))
print(np.round(np.array(modes)[::15,[0,5,10,11,12,14,16]],5))
r=load('burn')
checks=[]
for L in (16,24,32):
    a=r[r[:,0]==L,3:].reshape(16,2,16,2).mean(axis=2)
    for j in (0,1):
        x=a[:,:,j]
        delta=x[:,1]-x[:,0]
        checks.append([L,j,*x.mean(0),delta.mean(),delta.std(ddof=1)/4])
save('checks','L,power,early,late,change,se',checks)
print(np.round(checks,6))

# Sensitivity check only. Trial state is the zero-coupling oscillator vacuum.
D=.35
v=.5895756573
gamma=2*v*D

def energy(k,g,T,a,b):
    initial=D*k*k
    omega=np.sqrt(initial**2+gamma*g*k*k)
    def logu(t):
        h=omega*(T-t)/2
        return np.log(np.cosh(h)+initial/omega*np.sinh(h))
    return 2*(logu(a)-logu(b))/(b-a)

# Match Phase 259 windows, including the same two-column least squares fit.
old=load('../phase259/scale')
k=2*np.sin(np.pi/np.arange(4,11,2))
def intercept(g):
    e=energy(k,g,8,2,4)
    return np.linalg.lstsq(np.array([k*k,k**4]).T,e**2,rcond=None)[0][0]
response=(intercept(1e-6)-intercept(0))/1e-6
assert np.allclose(energy(k,0,8,2,4),D*k*k)
joint=[]
for z in [.01,.025]:
    a,=old[(old[:,0]==z)&(old[:,1]==2)]
    joint.append([z,response,a[-2]/(response*z),a[-1]/(response*z)])
save('joint','z,projected_response,implied_g_over_z,se',joint)
print(joint)
control=[]
for L in [16,24,32]:
    k=2*np.sin(np.pi*np.arange(1,3)/L)
    for g in [.0025,.025]:
        for T in [16,64,128,256]:
            e=energy(k,g,T,0,8)
            pole=np.sqrt((D*k*k)**2+gamma*g*k*k)
            def power(x):
                return np.log(x[1]/x[0])/np.log(k[1]/k[0])
            control.append([L,g,T,k[0],pole[0],e[0],power(pole),power(e)])
save('projection','L,g,T,k1,pole,E08,p_pole,p08',control)
print(np.round(control[-4:],5))
