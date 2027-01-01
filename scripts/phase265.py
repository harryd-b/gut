"""Paired chain estimates on exactly the Phase 264 zero-winding configurations."""
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'data'/'phase265'
root.mkdir(parents=True,exist_ok=True)

def read(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,fmt='%.12g',comments='')

def stat(x):
    return [x[0],x[1:].std()*np.sqrt(15)]

def compute():
    a=read('chains')
    prior=read('../phase264/chains')
    assert a.shape==(2368,9)
    rows=[];controls=[]
    for L in [6,8,12,16,24]:
        for m in [1,2]:
            results=[]
            for p in range(9 if L==24 else 7):
                x=a[(a[:,0]==L)&(a[:,4]==p)&(a[:,6]==m)]
                assert np.array_equal(x[:,1],np.repeat(np.arange(16),2))
                if p==0:
                    old=prior[(prior[:,0]==L)&(prior[:,1]==0)&(prior[:,5]==0)&(prior[:,6]==m)]
                    np.testing.assert_allclose(x[:,7:],old[:,10:12],rtol=0,atol=1e-13)
                means=x[:,7:].reshape(16,2,2).mean(1)
                T,B=np.vstack([means.mean(0),(means.sum(0)-means)/15]).T
                results.append((T,B,B/T))
                t0,b0,r0=results[0]
                rows.append([L,m,p,x[0,5],*stat(T),*stat(B),*stat(B/T),*stat(B-b0),
                             *stat(B/b0),*stat(B/T-r0)])
            for j in ([4,5,6,7,8] if L==24 else [4,5,6]):
                controls.append([L,m,j,*stat(results[3][1]-results[j][1]),
                                 *stat(results[3][0]-results[j][0])])
    save('modes','L,m,probe,amplitude,ST,seT,SL,seL,ratio,seRatio,deltaSL,seDelta,factor,seFactor,deltaRatio,seDeltaRatio',rows)
    save('controls','L,m,reference,deltaSL,seL,deltaST,seT',controls)
if __name__=='__main__':compute()
