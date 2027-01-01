import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data'/'phase261'

def load(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,comments='',fmt='%.11g')

def jack(x):
    assert len(x)==16
    return np.vstack([x.sum(0),x.sum(0)-x])

def stat(x):
    return [x[0],np.sqrt(15)*np.std(x[1:])]

a=load('static')
old=load('../phase260/static')
assert np.array_equal(a[:,[0,1,3]],old[:,[0,1,3]])
pooled=a.copy()
pooled[:,4:]+=old[:,4:]
prior=load('../phase260/pairs')
pairs=[]; y=[]; design=[]
for L in [4,6,8,10]:
    for d in range(1,L//2+1):
        slopes=[]
        for r in [old,a,pooled]:
            s=r[(r[:,0]==L)&(r[:,3]==d)]
            assert np.array_equal(s[:,1],np.arange(16))
            mass,total=jack(s[:,4:]).T
            slopes.append(total/(2*mass))
        if d==1:
            ref=np.array(slopes)
            continue
        p,=prior[(prior[:,0]==L)&(prior[:,1]==d)]
        diff=np.array(slopes)-ref
        np.testing.assert_allclose(stat(diff[0]),p[3:5],atol=1e-10)
        pairs.append([L,d,p[2],*stat(diff[0]),*stat(diff[1]),*stat(diff[2]),*stat(diff[1]-diff[0])])
        design.append([p[2],d-1])
        y.append(diff)
save('pairs','L,d,shape,old,seold,new,senew,pooled,sepool,change,sechange',pairs)
fits=[]
for i,x in enumerate(np.array(design).T):
    for limit in [4,6,8]:
        mask=np.array(pairs)[:,0]>=limit
        v=x[mask]
        obs=np.array(y)[mask]
        for j in range(3):
            coef=v@obs[:,j]/(v@v)
            fits.append([i,limit,j,*stat(coef),np.mean((obs[:,j,0]-coef[0]*v)**2)**.5])
save('fits','linear,minL,sample,coef,se,rms',fits)
print(np.round(pairs,5))
print(np.round(fits[2::3],5))
# Exploratory transfer test. Estimate each amplitude at L=4 only.
transfer=[]
for j,(L,d,*_) in enumerate(pairs[1:],1):
    values=[L,d]
    for i in [0,1]:
        pred=y[0][2]*design[j][i]/design[0][i]
        values.extend([pred[0],*stat(y[j][2]-pred)])
    transfer.append(values)
save('transfer','L,d,coulomb,resC,seC,linear,resL,seL',transfer)
print('Transfer',np.round(transfer[:2],6))

def power(k,g,T):
    w0=.35*k*k
    w=np.sqrt(w0*w0+2*.5895756573*.35*g*k*k)
    def logu(t):
        h=w*(T-t)/2
        return np.log(np.cosh(h)+w0/w*np.sinh(h))
    e=(logu(0)-logu(8))/4
    return np.log(e[1]/e[0])/np.log(k[1]/k[0])

out=[]
paths=np.vstack([load('paths'),load('matched')])
for L in (16,24,32):
    k=2*np.sin(np.pi*np.arange(1,3)/L)
    for z in np.unique(paths[:,1]):
        for t in (64,128,256):
            r=paths[(paths[:,0]==L)&(paths[:,1]==z)&(paths[:,4]==t)]
            assert len(r)==(64 if z==.025 else 160)
            assert np.array_equal(r[:,2],np.repeat(np.arange(16),len(r)//16))
            w=np.exp(r[:,5]-r[:,5].max())
            ess=w.sum()**2/(w@w*len(w))
            chains=np.column_stack([w,w[:,None]*r[:,6:]]).reshape(16,-1,7).sum(1)
            largest=chains[:,0].max()/w.sum()
            gate=ess>=.1 and largest<=.25
            predicted=power(k,z*fits[2][3],t)
            base=[L,z,t,len(r),ess,largest,int(gate),predicted]
            if not gate:
                out.append(base+[np.nan]*10)
                continue
            x=jack(chains)
            C=(x[:,1:]/x[:,:1]).reshape(17,2,3)
            assert np.all(C>0)
            a,b,c=C.transpose(2,0,1)
            def exponent(e):
                return np.log(e[:,1]/e[:,0])/np.log(k[1]/k[0]) if np.all(e>0) else np.full(17,np.nan)
            e=np.log(a/c)/8
            out.append(base+stat(e[:,0])+stat(e[:,1])+stat(exponent(e))+stat(exponent(np.log(a/b)))+stat(exponent(np.log(b/c))))
save('dispersion','L,z,T,N,ess,max_chain,gate,model_p,E1,se1,E2,se2,p08,se08,p04,se04,p48,se48',out)
print(np.round(np.array(out)[:,[0,1,2,4,5,7,12,13,14,16]],4))
