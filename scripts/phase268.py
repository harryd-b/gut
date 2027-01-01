"""Symmetry-resolved variational spectroscopy. No negative values clipped."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
root=Path(__file__).resolve().parents[1]/'data'/'phase268'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.12g')
def jk(a):
    return np.concatenate([a.mean(0,keepdims=True),(a.sum(0)-a)/(len(a)-1)])
def est(a):
    return [a[0],np.std(a[1:])*np.sqrt(len(a)-2)]
def ok(a):
    return np.all(a>0) and a[0]>3*est(a)[1]
def lograte(a,b,dt):
    if ok(a) and ok(b):return np.log(a/b)/dt
    return np.full_like(a,np.nan)
blocks=[[0,1,2],[3],[4,5,6],[7],[8]]
group=np.array([next(j for j,b in enumerate(blocks) if i in b) for i in range(9)])
lags=np.array([0,.25,.5,1,2,4,8,16])
tri=np.triu_indices(9)
rows=[];energy=[];exp=[];probes=[];stats=[];slow=[];summ=[]
ref=np.loadtxt(root.parent/'phase266/correlations.csv',delimiter=',',skiprows=1)
composite=[]
for run,file in enumerate(['chains','repeat','extra']):
    raw=np.loadtxt(root/(file+'.csv'),delimiter=',',skiprows=1)
    N=48 if run==2 else 16
    assert np.isfinite(raw[:,:50]).all()
    for L in [6,8,12,16,24]:
        first={}
        for m in [1,2]:
            k=2*np.sin(np.pi*m/L)
            key=[run,L,m,k]
            table=raw[(raw[:,0]==L)&(raw[:,3]==m)].reshape(N,2,8,-1)
            assert np.all(table[:,:,:,4]==lags) and np.all(table[:,:,:,1]==np.arange(N)[:,None,None]+100*run)
            assert np.all(table[:,:,:,2]==np.arange(2)[None,:,None])
            val=table[:,:,:,5:50]
            C=np.zeros((N+1,8,9,9))
            C[:,:,tri[0],tri[1]]=jk(val.mean(1))
            C[:,:,tri[1],tri[0]]=C[:,:,tri[0],tri[1]]
            delta=jk(val[:,1]-val[:,0])
            assert np.linalg.eigvalsh(C[:,0]).min()>0
            diag=C[:,0].diagonal(axis1=1,axis2=2)
            if m==1:fund=C[:,:,0,0]
            elif run==2:
                extra=jk(table[:,:,:,50:].mean(1))
                assert np.isfinite(extra).all()
                for j,op in enumerate([4,7]):
                    q=extra[:,:,2*j]
                    for i,t in enumerate(lags):
                        pred=(fund[:,i]/fund[:,0])**2
                        actual=q[:,i]/q[:,0]
                        cross=extra[:,i,2*j+1]/np.sqrt(q[:,0]*diag[:,op])
                        ee=lograte(q[:,0],q[:,i],t) if t else np.full(N+1,np.nan)
                        composite.append([L,k,j,t,*est(actual),*est(pred),*est(actual-pred),*est(cross),*est(ee)])
            for i,t in enumerate(lags):
                for b,(x,y) in enumerate(zip(*tri)):
                    c=C[:,i,x,y]
                    norm=c/np.sqrt(diag[:,x]*diag[:,y])
                    h,s=est(delta[:,i,b])
                    rows.append(key+[t,x,y,int(group[x]==group[y]),*est(c),*est(norm),h/s])
                for j in range(9):
                    a=C[:,i,j,j]
                    probes.append(key+[t,j,*est(a),*est(a/diag[:,j])])
            # Phase 266 did not repeat L=8 or L=16 in its third run.
            refRun=0 if run==2 and L in (8,16) else run
            for j in range(3):
                x,s=est(diag[:,[0,1,3][j]])
                a=ref[(ref[:,0]==refRun)&(ref[:,1]==L)&(ref[:,2]==m)&(ref[:,4]==0)&(ref[:,5]==0)][0]
                stats.append(key+[j,x,a[6+2*j],(x-a[6+2*j])/np.hypot(s,a[7+2*j])])
            for g,ids in enumerate(blocks):
                S=C[:,:,ids,:][:,:,:,ids]
                eig=np.ones((N+1,8,len(ids)))
                for b in range(N+1):
                    for i in range(1,8):
                        eig[b,i]=eigh(S[b,i],S[b,0],eigvals_only=True)[::-1]
                for r in range(len(ids)):
                    for i,t in enumerate(lags[1:],1):
                        x=eig[:,i,r]
                        e=lograte(eig[:,0,r],x,t)
                        el=lograte(eig[:,i-1,r],x,t-lags[i-1])
                        energy.append(key+[g,r,t,*est(x),*est(e),*est(el)])
                        if m==1:first[g,r,i]=e,el,k
                        else:
                            a,b,k1=first[g,r,i]
                            def z(a,e):
                                return est(np.log(e/a)/np.log(k/k1)) if ok(a) and ok(e) else [np.nan]*2
                            exp.append([run,L,g,r,t,*z(a,e),*z(b,el)])
                # Directions fixed from the other half of the independent chains.
                base=val.mean(1)
                for split in range(2):
                    train=np.split(base,2)[split].mean(0)
                    B=np.zeros((8,9,9))
                    B[:,tri[0],tri[1]]=train;B[:,tri[1],tri[0]]=train
                    R=B[:,ids,:][:,:,ids]
                    w,Y=eigh(R[3],R[0])
                    coeff=Y[:,-1]
                    for i,t in enumerate(lags):
                        test=2*S[0,i]-R[i]
                        summ.append(key+[g,split,t,w[-1],coeff@test@coeff/(coeff@(2*S[0,0]-R[0])@coeff)])
                if g==0:
                    for i,t in enumerate(lags):
                        a=S[:,i]
                        ratio=a[:,0,1]/np.sqrt(np.maximum(a[:,0,0]*a[:,1,1],1e-100))
                        ov=est(ratio) if ok(a[:,0,0]) and ok(a[:,1,1]) else [np.nan]*2
                        slow.append(key+[t,*ov,*est(eig[:,i,0]-a[:,0,0]/diag[:,0])])
prefix='run,L,m,k,'
save('correlations',prefix+'t,i,j,allowed,C,se,normalized,seNorm,splitZ',rows)
save('diagonal',prefix+'t,i,C,se,normalized,seNorm',probes)
save('energies',prefix+'block,rank,t,lambda,seLambda,E0t,seE,Eprev,sePrev',energy)
save('powers','run,L,block,rank,t,z0t,se,zPrev,sePrev',exp)
save('checks',prefix+'channel,C0,phase266,pull',stats)
save('validation',prefix+'block,trainHalf,t,trainLambda1,testRatio',summ)
save('overlap',prefix+'t,DT,se,improvement,seImprovement',slow)
save('composite','L,k,kind,t,Q,seQ,pred,sePred,delta,seDelta,cross,seCross,E,seE',composite)
for a in [np.array(rows),np.array(stats)]:
    print('max check',np.max(abs(a[:,-1])))
x=np.array(energy)
print('principal energies at time 1, m=1')
print(x[(x[:,0]==0)&(x[:,2]==1)&(x[:,5]==0)&(x[:,6]==1),9].reshape(5,5))
print('L24 m1 time 1')
print(x[(x[:,1]==24)&(x[:,2]==1)&(x[:,6]==1)][:,[0,4,5,7,8,9,10]].round(5))
