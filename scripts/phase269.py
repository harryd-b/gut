"""Stationary correlations and holdout checks. Times in parent units."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
root=Path(__file__).resolve().parents[1]/'data'/'phase269'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.12g')
def jk(a):
    return np.concatenate([a.mean(0,keepdims=True),(a.sum(0)-a)/(len(a)-1)])
def est(a):
    return [a[0],np.std(a[1:])*np.sqrt(len(a)-2)]
def ok(a):
    return np.all(a>0) and a[0]>3*est(a)[1]
def slope(a,b,t):
    return np.log(a/b)/t if ok(a) and ok(b) else np.full(len(a),np.nan)
def pull(a):
    x,s=est(a)
    return x/s if s>0 else np.nan
blocks=[[0,1,2,3],[4,5],[6],[7,8],[9]]
pairs=[(i,j) for group in blocks for i in group for j in group if j>=i]
t=np.array([0,.25,.5,1,2,4,8,16])
Ls=[6,8,12,16,24]
vac=[];moment=[];diag=[];levels=[];checks=[];corr=[];fits=[];match=[]
for run,file in enumerate(['chains','repeat','extra','pair']):
    raw=np.loadtxt(root/(file+'.csv'),delimiter=',',skiprows=1)
    assert np.isfinite(raw).all()
    for arm in sorted(set(raw[:,1].astype(int))):
        rates={}
        for L in Ls:
            x=raw[(raw[:,0]==L)&(raw[:,1]==arm)].reshape(16,2,3,8,-1)
            assert np.all(x[:,:,:,:,2]==np.arange(16)[:,None,None,None]+100*run)
            assert np.all(x[:,:,:,:,3]==np.arange(2)[None,:,None,None])
            assert np.all(x[:,:,:,:,4]==np.arange(3)[None,None,:,None])
            assert np.all(x[:,:,:,:,5]==t)
            v=jk(x[:,:,0,0,6:11].mean(1))
            vac.append([run,arm,L,*sum([est(z) for z in v.T],[]),pull(v[:,2]-v[:,4])])
            for m in range(3):
                if m==0 and arm==4:
                    rates[L,m,0]=np.full(17,np.nan)
                    for it in range(1,len(t)):rates[L,m,it]=np.full(17,np.nan)
                    continue
                k=2*np.sin(np.pi*m/L)
                key=[run,arm,L,m,k]
                z=x[:,:,m,:,11:]
                a=jk(z.mean(1))
                C=np.zeros((17,len(t),10,10))
                for b,(i,j) in enumerate(pairs):
                    C[:,:,i,j]=C[:,:,j,i]=a[:,:,b]
                if m==0:
                    means=v[:,[1,0]]*np.array([1.,3.])
                    C[:,:,7:9,7:9]-=L**3*(means[:,None,:,None]*means[:,None,None,:])
                np.testing.assert_allclose(C[:,:,9,9],k*k*C[:,:,4,4],atol=2e-10)
                if arm==0:assert abs(C[:,:,4,4]).max()<1e-10
                for it,tm in enumerate(t):
                    for i,j in pairs:
                        corr.append(key+[tm,i,j,*est(C[:,it,i,j])])
                    for j in range(10):
                        o=C[:,:,j,j]
                        lag=slope(o[:,it-1],o[:,it],tm-t[it-1]) if it else np.full(17,np.nan)
                        e=slope(o[:,0],o[:,it],tm) if it else np.full(17,np.nan)
                        diag.append(key+[tm,j,*est(o[:,it]),*est(e),*est(lag)])
                        if j==0:rates[L,m,it]=e
                for col in [0,4,6,9]:
                    d=z[:,1,0,pairs.index((col,col))]-z[:,0,0,pairs.index((col,col))]
                    if np.std(d)>1e-14:checks.append(key+[col,pull(jk(d))])
                # Dirichlet moment HD = (matter + k curl) acting on the vacuum.
                D=C[:,0,0,0];M=C[:,0,0,2];P=k*C[:,0,0,3]
                activity=v[:,2:5].sum(1)/6
                if arm==4:assert np.max(activity)<2/L**3
                E=(M+P)/D if ok(D) else np.full(17,np.nan)
                moment.append(key+sum([est(q) for q in [D,M,P,activity,M-activity,E]],[]))
                for g,ids in enumerate(blocks[:-1]):
                    if m==0 and g>0:continue
                    if m==0:ids=[0,2]
                    if not arm:ids=[j for j in ids if j not in [2,4,5,7]]
                    if not ids or (not arm and not m):continue
                    S=C[:,:,ids,:][:,:,:,ids]
                    assert np.linalg.eigvalsh(S[:,0]).min()>0
                    eig=np.ones((17,8,len(ids)))
                    for b in range(17):
                        for it in range(1,8):
                            eig[b,it]=eigh(S[b,it],S[b,0],eigvals_only=True)[::-1]
                    for r in range(len(ids)):
                        for it in range(1,8):
                            y=eig[:,it,r]
                            e=slope(eig[:,0,r],y,t[it])
                            lag=slope(eig[:,it-1,r],y,t[it]-t[it-1])
                            levels.append(key+[g,r,t[it],*est(y),*est(e),*est(lag)])
        # Fit nonzero modes only. Each deleted chain index spans independent
        # chains from all sizes. Compare against the untrained zero mode.
        for it in [3,4,5]:
            for L0,m0,L1,m1 in [(6,1,12,2),(8,1,16,2),(12,1,24,2)]:
                x,y=rates[L0,m0,it],rates[L1,m1,it]
                match.append([run,arm,t[it],L0,L1,*est(x),*est(y),*est(y-x)])
            for cut in [1.01,.8]:
                points=[(L,m) for L in Ls for m in (1,2) if 2*np.sin(m*np.pi/L)<cut and ok(rates[L,m,it])]
                k=np.array([2*np.sin(m*np.pi/L) for L,m in points])
                y=np.array([rates[L,m,it] for L,m in points])
                assert len(k)>=5
                X=np.array([np.ones_like(k),k**2,k**4]).T
                par=np.linalg.pinv(X)@y**2
                def rmse(d):return np.sqrt((d*d).mean())
                def residual(f):return rmse(y[:,0]-f*(f@y[:,0])/(f@f))
                other=np.linalg.pinv(X[:,:2])@y
                pred=X@par[:,0]
                G=np.sqrt(par[0]) if np.all(par[0]>0) else np.full(17,np.nan)
                fits.append([run,arm,t[it],cut,len(k),*est(par[0]),*est(par[1]),*est(par[2]),*est(G),
                             *est(rates[24,0,it]),residual(k),residual(k*k),
                             rmse(np.sqrt(pred)-y[:,0]) if pred.min()>0 else np.nan,
                             *est(other[0]),*est(other[1]),rmse(X[:,:2]@other[:,0]-y[:,0])])
prefix='run,arm,L,m,k,'
save('vacuum','run,arm,L,occupied,seOccupied,charged,seCharged,ann,seAnn,hop,seHop,create,seCreate,balancePull',vac)
save('moments',prefix+'D,seD,matter,seMatter,curl,seCurl,activity,seActivity,difference,seDiff,mean,seMean',moment)
save('correlations',prefix+'t,i,j,C,se',corr)
save('diagonal',prefix+'t,i,C,se,E,seE,Eprev,sePrev',diag)
save('levels',prefix+'block,rank,t,lambda,se,E,seE,Eprev,sePrev',levels)
save('splits',prefix+'i,pull',checks)
save('fits','run,arm,t,cut,n,gap2,seGap2,B,seB,A,seA,gap,seGap,uniform,seUniform,rmsLinear,rmsQuadratic,rmsThree,g,seG,D,seD,rmsOffset',fits)
save('matched','run,arm,t,L1,L2,E1,se1,E2,se2,difference,seDiff',match)
f=np.array(fits)
print(f[(f[:,2]==1)&(f[:,3]>1)][:,[0,1,5,7,9,11,13,15,16,17,18,20,22]].round(5))
print('max split',np.max(abs(np.array(checks)[:,-1])))
print('max activity pull',np.max([abs(r[13]/r[14]) for r in moment if r[1]]))
