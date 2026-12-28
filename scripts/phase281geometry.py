"""Count basis dimensions and interior edges without diagonalising any Hamiltonian."""
from itertools import product,combinations
from pathlib import Path
import csv
import numpy as np

def geometry(L,W,d,x,y):
    sites=list(np.ndindex(L,W))
    def dist(a,b):return abs(a[0]-b[0])+abs(a[1]-b[1])
    edges=[e for e in combinations(sites,2) if dist(*e)==1]
    Q=[(x+k,y) for k in (0,1,d,d+1)]
    pairs=[(Q[i],Q[j]) for i,j in [(0,2),(1,3),(0,3),(1,2)]]
    cuts=np.array(list(product([-1,0,1],repeat=W)))
    sizes=[]
    for i,j in pairs:
        q=np.zeros((L,W),int)
        q[i]=1
        q[j]=-1
        b=(abs(cuts).sum(1)==0)*1
        for col in q:
            z=(col+cuts[:,None,:]-cuts[None,:,:]).cumsum(2)
            b=b@((abs(z).max(2)<=1)&(z[:,:,-1]==0))
        sizes.append(int(b[len(cuts)//2])*2**((L-1)*(W-1)))
    r=[min(dist(a,b) for a in e for b in Q) for e in edges]
    bridge=[e for e,k in zip(edges,r) if k>=2 and all(x+1<a[0]<x+d for a in e)]
    for e in edges:
        assert sum(s*int(i not in e and j not in e) for s,(i,j) in zip([1,1,-1,-1],pairs))==0
    for func,expected in [(lambda t:-1/t,2/(d*(d*d-1))),(np.log,np.log(d*d/(d*d-1))),(lambda t:t,0)]:
        assert abs(2*func(d)-func(d-1)-func(d+1)-expected)<1e-12
    return dict(L=L,W=W,d=d,x=x,y=y,r0=r.count(0),r1=r.count(1),r2plus=sum(k>=2 for k in r),
                interior=len(bridge),longitudinal=sum(a[0]!=b[0] for a,b in bridge),
                maxStates=max(sizes),armStates=str(sizes))

if __name__=='__main__':
    rows=[]
    for L,W in [(5,3),(6,3),(7,3),(5,2),(7,2),(9,2)]:
        for d in (range(3,7) if L==9 else [3]):
            for x,y in product(range(L-d-1),range((W+1)//2)):
                row=geometry(L,W,d,x,y)
                row['scope']='size only' if W==3 and L>5 else 'planned'
                rows.append(row)
                if (L,W,d,x,y)==(9,2,5,1):
                    assert row['interior']==3 and row['longitudinal']==2
                if (L,W,d)==(9,2,6):
                    assert row['interior']==6 and row['longitudinal']==4
    root=Path(__file__).resolve().parents[1]/'data'/'phase281'
    root.mkdir(exist_ok=True)
    with (root/'geometry.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
