"""Within-size pair contrasts and finite-window comparison, Phase 262."""
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parents[1]/'data'/'phase262'

def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,comments='',fmt='%.11g')

def jack(x):
    return np.vstack([x.sum(0),x.sum(0)-x])

def se(x):
    return np.sqrt(len(x)-2)*np.std(x[1:],axis=0)

def stats(x):
    return [x[0],se(x)]

def shapes(L):
    k=4*np.sin(np.pi*np.arange(L)/L)**2
    lap=k[:,None,None]+k[None,:,None]+k
    lap[0,0,0]=np.inf
    G=np.fft.ifftn(1/lap).real[:,0,0]
    d=np.arange(2,L//2+1)
    return np.array([G[1]-G[d]+(d*d-1)/(2*L**3),d-1])

r=load('static')
pairs=[]; end=[]; fits=[]; allx=[]; ally=[]
for L in [6,8,10,12]:
    obs=[]
    for d in range(1,L//2+1):
        a=r[(r[:,0]==L)&(r[:,3]==d)]
        assert np.array_equal(a[:,1],np.arange(32))
        mass,total=jack(a[:,4:]).T
        if d==1: ref=total/(2*mass)
        else: obs.append(total/(2*mass)-ref)
    Y=np.array(obs)
    X=shapes(L)
    allx.append(X); ally.append(Y)
    residual=Y[None,:,:]-(X/X[:,:1])[:,:,None]*Y[0]
    for j in range(len(Y)):
        row=[L,j+2,*stats(Y[j])]
        for i in [0,1]:
            row.extend([X[i,j]/X[i,0]*Y[0,0],*stats(residual[i,j])])
        pairs.append(row)
    end.append(residual[:,-1,:])
    for i,x in enumerate(X):
        coef=x@Y/(x@x)
        fits.append([L,i,*stats(coef),np.mean((Y[1:,0]-Y[0,0]*x[1:]/x[0])**2)**.5])
save('pairs','L,d,delta,se,coul,resC,seC,linear,resL,seL',pairs)
save('volumes','L,linear,fit,se,heldout_rms',fits)
combined=[]
for first in [0,1]:
    X=np.hstack(allx[first:])
    Y=np.vstack(ally[first:])
    for i,x in enumerate(X):
        # Independent sizes, preserve common d=1 and d=2 covariance within each.
        v=np.array(end)[first:,i,:]
        avg=v[:,0].mean()
        error=np.linalg.norm(se(v.T))/len(v)
        coeff=x@Y/(x@x)
        if i==0 and first==0: g=coeff
        combined.append([6+2*first,i,*stats(coeff),avg,error,avg/error])
save('combined','minL,linear,fit,se,mean_endpoint_residual,error,standardized',combined)
print('Static',np.round(combined,5))
print('Endpoints',np.round([x for x in pairs if x[1]==x[0]//2],5))

def model(L,z,t,slope):
    D=.35; gamma=2*.5895756573*D
    k=2*np.sin(np.pi*np.arange(1,3)/L)
    w0=D*k*k
    w=np.sqrt(w0*w0+gamma*z*slope*k*k)
    def logu(lag):
        a=w*(t-lag)/2
        return np.log(np.cosh(a)+w0/w*np.sinh(a))
    return (logu(0)-logu(4))/2

paths=load('paths')
rows=[]; comp=[]
for L,count in [(8,48),(12,24),(16,12),(24,6)]:
    baseline={}
    for z,b in [(0,0),(.01,1),(.025,0),(.025,1)]:
        fractions=[]
        for t in (8,16,32,64):
            r=paths[(paths[:,0]==L)&(paths[:,1]==z)&(paths[:,2]==b)&(paths[:,5]==t)]
            assert np.array_equal(r[:,3],np.repeat(np.arange(16),count))
            w=np.exp(r[:,6]-r[:,6].max())
            chains=np.column_stack([w,w[:,None]*r[:,7:]]).reshape(16,count,7).sum(1)
            frac=w.sum()**2/(w@w*len(w))
            mx=chains[:,0].max()/w.sum()
            ok=frac>=.10 and mx<=.25
            fractions.append(round(frac,3) if ok else -round(frac,3))
            prefix=[L,z,b,t,len(w),frac,mx,int(ok)]
            if not ok:
                rows.append(prefix+[np.nan]*8)
                continue
            x=jack(chains)
            C=(x[:,1:]/x[:,:1]).reshape(17,2,3)
            row=prefix[:]
            for m in range(2):
                valid=np.all(C[:,m,:]>0)
                if not valid:
                    row.extend([np.nan]*4)
                    continue
                E=np.log(C[:,m,0]/C[:,m,2])/4
                drift=np.log(C[:,m,0]*C[:,m,2]/C[:,m,1]**2)/2
                row.extend([*stats(E),*stats(drift)])
                if z==0: baseline[t,m]=E
                elif (t,m) in baseline:
                    diff=E[0]-baseline[t,m][0]
                    err=np.hypot(se(E),se(baseline[t,m]))
                    pred=np.array([model(L,z,t,a)[m]-model(L,0,t,0)[m] for a in g])
                    comp.append([L,z,b,t,m+1,diff,err,*stats(pred),pred[0]/err,
                                 (diff-pred[0])/np.hypot(err,se(pred))])
            rows.append(row)
        print(L,z,b,fractions)
save('modes','L,z,guide,T,N,ess,max_chain,gate,E1,se1,drift1,sed1,E2,se2,drift2,sed2',rows)
save('comparison','L,z,guide,T,m,shift,se,pred,static_se,sensitivity,residual_sigma',comp)
print('comparisons',len(comp),'max sensitivity',max(abs(x[9]) for x in comp))
print('max residual',max(abs(x[-1]) for x in comp))

# Independent confirmation. Arms have no common seeds.
fresh=load('confirm')
results=[]; energies=[]; slopes=[]
for z in [0,.025]:
    r=fresh[fresh[:,0]==z]
    assert np.array_equal(r[:,1],np.repeat(np.arange(32),512))
    w=np.exp(r[:,3]-r[:,3].max())
    c=np.column_stack([w,w[:,None]*r[:,4:]]).reshape(32,512,4).sum(1)
    frac=w.sum()**2/((w@w)*len(w))
    mx=c[:,0].max()/w.sum()
    assert frac>=.10 and mx<=.25
    a=jack(c)
    C=a[:,1:]/a[:,:1]
    assert np.all(C>0)
    E=np.log(C[:,0]/C[:,2])/4
    drift=np.log(C[:,0]*C[:,2]/C[:,1]**2)/2
    energies.append(E)
    slopes.append(np.log(C[:,:-1]/C[:,1:])/2)
    results.append([z,len(w),frac,mx,*C[0],*stats(E),*stats(drift)])
save('confirmation','z,N,ess,max_chain,C0,C2,C4,E04,se,drift,drift_se',results)
diff=energies[1][0]-energies[0][0]
err=np.hypot(*map(se,energies))
test=[]
for label,c in enumerate([np.zeros_like(g),g,np.array(allx[1][0])@ally[1]/(allx[1][0]@allx[1][0])]):
    prediction=np.array([model(8,.025,16,a)[0]-model(8,0,16,0)[0] for a in c])
    test.append([label,diff,err,*stats(prediction),(diff-prediction[0])/np.hypot(err,se(prediction))])
save('prediction','model,observed,se,predicted,static_se,residual_sigma',test)
print('fresh',np.round(results,7),np.round(test,7))
print('lag shifts',slopes[1][0]-slopes[0][0],np.hypot(*map(se,slopes)))
