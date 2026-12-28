"""Neutral strings and interference readout."""
from phase276base import root as previous,model,strip,links,read as old
from itertools import permutations,combinations
import numpy as np
root=previous.parent/'phase277'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.15g')
def read(name):
    return np.genfromtxt(root/(name+'.csv'),delimiter=',',names=True)
def routes(L):
    if not L:
        # Cube coordinates (x,y,z) in Phase 270 order.
        pts=[(x,y,z) for x in [0,1] for y,z in [(0,0),(0,1),(1,1),(1,0)]]
        for end in (5,6):
            out=[]
            for order in permutations(np.flatnonzero(pts[end])):
                a=np.zeros(3,int);path=[0]
                for j in order:
                    a[j]=1
                    path.append(pts.index(tuple(a)))
                out.append(path)
            yield end,out
    else:
        for d in range(1,L):
            yield 2*d+1,[list(range(0,2*i+1,2))+list(range(2*i+1,2*d+2,2)) for i in range(d+1)]
            yield 2*d,[list(range(0,2*d+1,2)),[0]+list(range(1,2*d+2,2))+[2*d]]
def pathinfo(A,L,path):
    edges=links if L==0 else strip(L)[0]
    assert len(path)==len(set(path))
    f=np.zeros(len(edges),int)
    I=np.eye(A.Q.shape[1],dtype=int)
    seq=[]
    for a,b in zip(path,path[1:]):
        sign=1 if (a,b) in edges else -1
        j=edges.index((a,b) if sign==1 else (b,a))
        f[j]=sign
        i=A.idx[(1+f)@A.keys]
        assert i>=0 and np.array_equal(A.Q[i],I[path[0]]-I[b])
        seq.append((j,sign))
    return i,seq

def fringe(a,b):
    # a and b can be amplitudes or final state vectors.
    x=np.vdot(a,a).real;y=np.vdot(b,b).real
    z=np.vdot(a,b)
    avg=x+y
    assert avg>0 and 2*abs(z)<=avg*(1+1e-10)
    phases=np.arange(4)*np.pi/2
    p=[np.linalg.norm(a+np.exp(1j*t)*b)**2 for t in phases]
    recon=(p[0]-p[2]+1j*(p[3]-p[1]))/4
    assert abs(recon-z)<1e-10*avg
    return [np.angle(z),2*abs(z)/avg,avg,avg+2*abs(z),*p]
def wrap(x):
    return np.angle(np.exp(1j*x))
def times(L,end):
    out=[(.5,0),(1.,0),(2.,0),(4.,0)]
    t=old('held')
    r=t[(t['L']==L)&(t['end']==end)&(t['field']==1)]
    if len(r):out.append((r[0]['t20'],1))
    return out
