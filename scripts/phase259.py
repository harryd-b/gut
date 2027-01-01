"""Full estimate followed by 16 delete-one-chain replicates."""
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parents[1]/'data'/'phase259'
raw=np.loadtxt(root/'samples.csv',delimiter=',',skiprows=1)
assert raw.shape==(864,14)
def err(x):
    return np.std(x[1:],axis=0)*np.sqrt(15)

def stats(x):
    return np.stack((x[0],err(x)),axis=-1).ravel()

def save(name,keys,fields,rows):
    head=keys+' '+' '.join(k+' '+k+'_se' for k in fields.split())
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head.replace(' ',','),comments='',fmt='%.11g')

def green(L):
    k=4*np.sin(np.pi*np.arange(L)/L)**2
    lap=k[:,None,None]+k[None,:,None]+k
    lap[0,0,0]=np.inf
    return np.fft.ifftn(1/lap).real[:,0,0]

spec=[]; pairs=[]; fits=[]; scale=[]; baseline={}
for z in [0,.01,.025]:
    modes=[]; shapes=[]; delta=[]
    for L in [4,6,8,10]:
        g=green(L)
        k=2*np.sin(np.pi/L)
        for d in range(L//2+1):
            rows=raw[(raw[:,0]==L)&(raw[:,1]==d)&(raw[:,4]==z)]
            assert np.array_equal(rows[:,2],np.arange(16))
            x=rows[:,[3,*range(5,14)]]
            a=x.sum(0)
            n,u,u2,w,w2,*c=np.vstack([a,a-x]).T
            ess=min((u*u/u2/n)[0],(w*w/w2/n)[0])
            assert ess>.1
            E=np.stack([-np.log(u/n)/4,-np.log(w/n)/8,-np.log(w/u)/4],axis=1)
            if d==0:
                vacuum=E
                C=np.array(c).T/w[:,None]
                assert np.all(C>0)
                om=-np.diff(np.log(C),axis=1)/[1,1,2,2]
                spec.append([L,z,k,ess,*stats(np.column_stack([C,om]))])
                modes.append(om)
            else:
                if d==1: ref=E
                shape=g[1]-g[d]+(d*d-1)/(2*L**3)
                pairs.append([L,z,d,ess,shape,d-1,*stats(np.column_stack([E-vacuum,E-ref]))])
                if d>1:
                    delta.append(E-ref)
                    shapes.append([shape,d-1])
    K=2*np.sin(np.pi/np.arange(4,11,2))
    for j in range(4):
        M=np.array(modes)[:,:,j].T
        p=np.log(M[:,0]/M[:,-1])/np.log(K[0]/K[-1])
        A,B=np.linalg.lstsq(np.array([K**2,K**4]).T,(M**2).T,rcond=None)[0]
        if z==0: baseline[j]=A
        shift=A-baseline[j]
        scale.append([z,j,*stats(np.column_stack([p,A,B,M[:,-1]/K[-1],shift]))])
    for j in range(3):
        y=np.array(delta)[:,:,j].T
        for ix,col in enumerate(np.array(shapes).T):
            coef=y@col/(col@col)
            rms=np.mean((y[0]-coef[0]*col)**2)**.5
            fits.append([z,j,ix,rms,*stats(coef)])
save('modes','L z k ess','C0 C1 C2 C4 C6 m01 m12 m24 m46',spec)
save('pairs','L z d ess coulomb linear','V4 V8 Vlate D4 D8 Dlate',pairs)
save('fits','z window linear rms','coefficient',fits)
save('scale','z interval','power speed2 curvature last_ratio shift',scale)
