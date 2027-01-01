"""Independent costs, long-wave stiffness and finite projector estimates."""
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]/'data'
def read(name):
    return np.loadtxt(root/(name+'.csv'),skiprows=1,delimiter=',')
def save(name,header,rows):
    np.savetxt(root/'phase267'/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.12g')
def jk(a):
    return np.concatenate([a.sum(0,keepdims=True),a.sum(0)-a])
def est(a):
    return [a[0],np.std(a[1:])*np.sqrt(len(a)-2)]
def rms(x):
    return np.mean(x*x,axis=-1)**.5

vis=read('phase256/extension/visits')
orb=read('phase256/extension/correlations')
vac=read('phase256/extension/vacuum')
modes=read('phase257/chains')
hist=read('phase267/hist')
fits=[];curves=[];kappas=[];freq=[]
for L in [8,12,16,24]:
    a=hist[hist[:,0]==L]
    h=np.zeros((16,L*L+1))
    np.add.at(h,(a[:,1].astype(int),a[:,3].astype(int)),a[:,4])
    W=np.arange(int(1.5*np.sqrt(L))+1)
    cost=-np.log(jk(h[:,W])/jk(h[:,0:1])/np.where(W==0,1,2))
    t=W**2/(2*L)
    kh=cost@t/(t@t)
    for j in W:freq.append([L,j,*est(cost[:,j]),kh[0]*t[j]])
    m=modes[(modes[:,0]==L)&(modes[:,1]==2)].reshape(16,2,-1)
    inv=jk(m[:,:,7].sum(1))/jk((m[:,:,10]*m[:,:,7]).sum(1))
    if L<16:
        kappas.append([L,*est(kh),*est(inv),*[np.nan]*4])
        continue
    v=vac[vac[:,0]==L].reshape(24,2,-1)
    kw=3*L*jk(v[:,:,7].sum(1))/jk(v[:,:,-1].sum(1))
    data=orb[orb[:,0]==L]
    p=vis[vis[:,0]==L].reshape(24,2,len(data),-1)
    assert np.all(p[:,:,:,8:11]==data[:,2:5])
    per=p[:,:,:,-1].sum(1)
    np.testing.assert_allclose((per/per[:,0:1]/data[:,5]).mean(0),data[:,8],atol=1e-10)
    counts=jk(per)
    info=-np.log(counts/counts[:,0:1]/data[:,5])
    r=data[:,6];G=data[:,7]
    train=(r>=2)&(r<=L/4)
    test=(r>L/4)&(r<=L/2)
    axis=data[:,3]==0
    safe=np.where(r==0,1,r)
    shapes=[-G,-1/(4*np.pi*safe),r,np.log(safe)]
    shapes.extend(-np.exp(-safe/xi)/(4*np.pi*safe) for xi in [1,2,4,8])
    k2=(2*np.sin(np.pi*np.arange(L)/L))**2
    lap=k2[:,None,None]+k2[None,:,None]+k2[None,None,:]
    lap[0,0,0]=np.inf
    def green(mass):
        return np.fft.ifftn(1/(lap+mass**2)).real[tuple(data[:,2:5].astype(int).T)]
    np.testing.assert_allclose(green(0),G,atol=1e-14)
    shapes.extend(-green(1/xi) for xi in [1,2,4,8,16,32])
    for code,x in enumerate(shapes):
        X=np.array([np.ones(len(r)),x]).T
        beta=info[:,train]@np.linalg.pinv(X[train]).T
        residual=info-beta@X.T
        fits.append([L,code,train.sum(),test.sum(),beta[0,0],*est(beta[:,1]),*est(rms(residual[:,test])),
                     rms(residual[0,test&axis]),rms(residual[0,test&~axis])])
        if code==0:
            kappas.append([L,*est(kh),*est(inv),*est(kw),*est(beta[:,1])])
            for j in np.flatnonzero(train|test):
                curves.append([L,*data[j,2:5],r[j],int(test[j]),*est(info[:,j]),G[j],residual[0,j]])
save('shapes','L,code,fitN,testN,offset,slope,seSlope,rms,seRms,axisRms,otherRms',fits)
save('pairs','L,x,y,z,r,heldout,I,seI,G,residual',curves)
save('stiffness','L,hist,seHist,mode,seMode,winding,seWinding,pair,sePair',kappas)
save('cost','L,W,cost,se,fit',freq)
print('stiffness',np.round(kappas,5))
print('test',np.array(fits)[:,[0,1,7,8]].round(6))

paths=read('phase267/paths')
proj=[];disp=[]
for L in [8,12,16]:
    for u in [0,.01,.025]:
        for T in [16,32]:
            a=paths[(paths[:,0]==L)&(paths[:,1]==u)&(paths[:,4]==T)].reshape(16,-1,12)
            assert np.all(a[:,:,2]==np.arange(16)[:,None])
            w=np.exp(a[:,:,5]-a[:,:,5].max())
            ess=w.sum()**2/((w*w).sum()*w.size)
            mass=w.sum(1).max()/w.sum()
            valid=ess>=.1 and mass<=.25
            C=jk((a[:,:,6:]*w[:,:,None]).sum(1))/jk(w.sum(1))[:,None]
            E=[];k=[]
            for j in [0,1]:
                d=C[:,3*j:3*j+3]
                k.append(2*np.sin(np.pi*(j+1)/L))
                def energy(i):
                    y=d[:,i]
                    if valid and np.all(d>0) and y[0]>3*est(y)[1]:
                        return np.log(d[:,0]/y)/(2*i)
                    return np.full(len(y),np.nan)
                e=energy(2)
                E.append(e)
                proj.append([L,u,T,j+1,k[-1],ess,mass,*est(d[:,0]),*est(energy(1)),*est(e)])
            z=np.log(E[1]/E[0])/np.log(k[1]/k[0]) if np.all(np.array(E)>0) else np.full(17,np.nan)
            A=((E[1]/k[1])**2-(E[0]/k[0])**2)/(k[1]**2-k[0]**2)
            B=(E[0]/k[0])**2-A*k[0]**2
            disp.append([L,u,T,*est(z),*est(A),*est(B)])
save('projected','L,u,T,m,k,ess,maxMass,C0,seC0,E02,se02,E04,se04',proj)
save('dispersion','L,u,T,z,seZ,A,seA,B,seB',disp)
print('dispersion',np.round(disp,5))
