"""Freeze predictions from two-row data only."""
import csv
from pathlib import Path
import numpy as np

root=Path(__file__).resolve().parents[1]/'data'/'phase279'
root.mkdir(exist_ok=True)
boxes=[(4,2),(5,2),(4,3),(5,3)]
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def probes(L,W):
    for x in range(L-1):
        for y in range(W-1):
            a=x*W+y
            yield 'square',x,y,(a,a+W+1,a+1,a+W)
    for name,p in [('S',[0,3,2,1]),('K2',[0,1,2,3]),('K3',[0,1,3,4])]:
        for x in range(L-max(p)):
            for y in range(W):
                yield name,x,y,tuple((x+t)*W+y for t in p)

def contrast(m,p):
    i,k,j,l=p
    return m[i,j]+m[k,l]-m[i,l]-m[k,j]

def kernels(L,W):
    pts=np.array(list(np.ndindex(L,W)))
    r=np.linalg.norm(pts[:,None]-pts,axis=2)
    a=(r==1).astype(float)
    g=-np.linalg.pinv(np.diag(a.sum(1))-a)
    r+=np.eye(L*W)
    return np.array([-1/r,np.log(r),r,g,a])

def freeze():
    data=np.genfromtxt(root.parent/'phase278'/'energies.csv',delimiter=',',names=True)
    rows=[]
    for pin in [0,1]:
        m=np.zeros((2,8,8))
        for t in data[(data['L']==4)&(data['g']==1)&(data['pin']==pin)]:
            s,i,j=map(int,[t['step'],t['i'],t['j']])
            m[s,i,j]=m[s,j,i]=t['E']
        for mode,M in [('total',m[1]),('change',m[1]-m[0])]:
            train=[p for n,x,y,p in probes(4,2) if n in ('S','K2') and y==0]
            v=np.array([contrast(M,p) for p in train])
            X=np.array([[contrast(h,p) for h in kernels(4,2)] for p in train])
            scales=np.maximum(0,(v@X[:,:4])/(X[:,:4]**2).sum(0))
            slope,J=np.linalg.solve(X[:,[2,4]],v)
            for L,W in boxes:
                H=kernels(L,W)
                rng=np.random.default_rng(279)
                bias=rng.normal(size=(L*W,1))+rng.normal(size=(1,L*W))
                for n,x,y,p in probes(L,W):
                    z=np.array([contrast(h,p) for h in H])
                    expected={'square':[0]*4,'S':[1,2*np.log(2),2,-2],
                              'K2':[1/3,np.log(4/3),0,-1],'K3':[1/12,np.log(9/8),0,0]}[n]
                    np.testing.assert_allclose(z[[0,1,2,4]],expected,atol=1e-12)
                    assert abs(contrast(bias,p))<1e-12
                    inv,log,line,green=z[:4]*scales
                    rows.append(dict(L=L,W=W,pin=pin,mode=mode,probe=n,x=x,y=y,
                        inverse=inv,log=log,line=line,green=green,mixed=slope*z[2]+J*z[4],
                        tension=slope,contact=J,graphUnit=z[3]))
    save('predictions',rows)
if __name__=='__main__':
    freeze()
