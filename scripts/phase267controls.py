"""Supplementary derivative, projection budget, and independent Gaussian control."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal
from phase258ac import basis,parent
root=Path(__file__).resolve().parents[1]/'data'
def read(name):
    return np.loadtxt(root/(name+'.csv'),skiprows=1,delimiter=',')
def save(name,header,rows):
    np.savetxt(root/'phase267'/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
def est(x):
    return x[0],np.std(x[1:])*np.sqrt(len(x)-2)
def slope(rows,L):
    h=np.zeros((16,L*L+1))
    np.add.at(h,(rows[:,1].astype(int),rows[:,3].astype(int)),rows[:,4])
    W=np.arange(int(1.5*np.sqrt(L))+1)
    H=np.vstack([h.sum(0),h.sum(0)-h])
    y=-np.log(H[:,W]/H[:,0:1]/np.where(W==0,1,2))
    t=W**2/(2*L)
    return y@t/(t@t)
scan=read('phase267/scan')
der=[]
for L in [8,12,16]:
    for j in [1,2]:
        km,sm=est(slope(scan[(scan[:,0]==-j)&(scan[:,1]==L),1:],L))
        kp,sp=est(slope(scan[(scan[:,0]==j)&(scan[:,1]==L),1:],L))
        der.append([L,.05*j,km,sm,kp,sp,(kp-km)/(.2*j),np.hypot(sm,sp)/(.2*j)])
save('derivatives','L,h,minus,seMinus,plus,sePlus,halfSlope,seSlope',der)
print('half slopes',np.round(der,5))
# Exact count derivative and zero-energy elimination. Retain all n<=median.
elim=[]
for d in [0,1]:
    F,edges=basis(2,0,d)
    n=(F**2).sum(1)
    H,v=parent(n,edges,2)
    H=H.toarray()
    keep=n<=np.median(n)
    R=H[keep][:,~keep]
    Q=H[~keep][:,~keep]
    S=H[keep][:,keep]-R@np.linalg.solve(Q,R.T)
    e=np.linalg.norm(S@v[keep])
    assert e<1e-12
    elim.append([d,len(n),sum(keep),np.linalg.eigvalsh(Q)[0],e])
save('elimination','pair,N,kept,discardedMinimum,residual',elim)
sectors=read('phase267/sectors')
s=sectors[(sectors[:,0]==4)&(sectors[:,1]==0)&(sectors[:,5]==0)]
count=[]
for d in [0,1,2,3]:
    F,_=basis(4,0,d)
    n=(F**2).sum(1)
    def logZ(b):return np.log(np.exp(-b*n).sum())
    h=1e-5
    b=np.log(2)
    fd=(logZ(b-h)-logZ(b+h))/(4*h)
    assert abs(fd-s[d,9])<1e-8
    count.append([d,fd,s[d,9],abs(fd-s[d,9])])
save('identity','d,finiteDifference,meanHalfN,error',count)

# Pure quadratic comparison. The extrapolated response is a scenario only.
v=1/read('phase267/stiffness')[-1,3]
D=.35
gamma=2*v*D
slope0=der[2][6] # L=12, h=.05
# Independent static minimum on a 6^3 graph via the incidence pseudoinverse.
L=6
I=np.eye(L**3)
idx=np.arange(L**3).reshape((L,)*3)
inc=np.hstack([I-I[:,np.roll(idx,-1,axis=i).ravel()] for i in range(3)])
Q=I[:,[0,0]]-I[:,[1,2]]
A=inc@inc.T
flux=inc.T@np.linalg.solve(A+np.ones_like(A)/len(A),Q)
assert np.max(abs(inc@flux-Q))<1e-11
lam=(2*np.sin(np.pi*np.arange(L)/L))**2
lap=lam[:,None,None]+lam[None,:,None]+lam[None,None,:]
lap[0,0,0]=np.inf
G=np.fft.ifftn(1/lap).real[0,0]
controls=[]
for u in [.01,.025,.1,.25]:
    for scale in [.5,1,2]:
        g=scale*slope0*u
        E=.5*g*(flux**2).sum(0)+.5*D**2/gamma*(Q**2).sum(0)
        gstat=(E[1]-E[0])/(G[1]-G[2])
        assert abs(gstat-g)<1e-12
        c=np.sqrt(g*gamma)
        ks=c/D
        # A is the canonical coordinate, D electric momentum, B=k A.
        # Discretize in A and recover <D^2> from the kinetic quadratic form.
        for ratio in [1,.25,.05]:
            k=ratio*ks
            p=g+D**2*k**2/gamma
            q=gamma*k*k
            width=(p/q)**.25
            x=np.linspace(-9,9,1801)*width
            h=x[1]-x[0]
            V=.5*q*x*x
            ev,Y=eigh_tridiagonal(p/h**2+V,np.full(len(x)-1,-p/(2*h*h)),select='i',select_range=(0,1))
            var=(Y[:,0]**2)@(x*x)
            power=2*(ev[0]-.5*q*var)/p
            spec=np.sqrt(k*k*var/power)/(4*np.pi)
            speed=(ev[1]-ev[0])/k
            assert abs(speed/np.sqrt(p*gamma)-1)<3e-5
            assert abs(spec/(np.sqrt(p/gamma)/(4*np.pi))-1)<3e-5
            controls.append([u,scale,gstat,gamma,c,ks,2*np.pi/ks,ratio,k,speed,gstat/(4*np.pi*c),spec])
save('gaussian','u,scale,gStatic,gamma,c,kStar,Lstar,ratio,k,speed,staticRoute,spectralRoute',controls)
print('control',np.round(np.array(controls)[5::9],6))
# Phase 262 entropy-matched family is an explicit area non-uniqueness check.
area=read('phase262/entropy')
for target in [.75,1.5,3]:
    a=area[area[:,1]==target]
    assert np.max(abs(a[:,3]-target))<1e-8 and np.ptp(a[:,6])>.01
print('max integral error',sectors[:,11].max())
