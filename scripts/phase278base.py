"""Fixed mobile-charge subspaces of the Phase 271 Hamiltonian."""
from phase277base import root as previous,strip,links,fringe
from phase270base import Space,P
from phase271base import parts,joint
from itertools import combinations
from scipy.sparse.linalg import eigsh
import numpy as np
root=previous.parent/'phase278'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.14g')
def read(name,phase=278):
    return np.genfromtxt(root.parent/('phase'+str(phase))/(name+'.csv'),delimiter=',',names=True)

def geometry(L):
    if L:
        return (*strip(L),np.array([(i,j) for i in range(L) for j in range(2)]))
    return links,P,np.array([(x,y,z) for x in range(2) for y,z in [(0,0),(0,1),(1,1),(1,0)]])

def prepare(L):
    edges,faces,points=geometry(L)
    A=Space(edges,faces)
    H,T=parts(A)
    H0=A.matrix(0)
    return A,H,H0,T

def indices(A,i,j):
    s=np.eye(A.Q.shape[1],dtype=int)
    ix=np.flatnonzero((A.Q==s[i]-s[j]).all(1))
    assert len(ix)>0 and np.all(A.N[ix]==2)
    return ix

def restrict(data,i,j):
    A,H,H0,T=data
    ix=indices(A,i,j)
    sub=lambda M:M[ix][:,ix].tocsr()
    fixed,off=sub(H),sub(H0)
    diff=fixed-off
    assert np.all(diff.diagonal()>0)
    diff.setdiag(0)
    assert np.linalg.norm(diff.data)<1e-12
    return ix,fixed,off,[sub(t) for t in T]

def ground(M):
    w,V=eigsh(M,k=2,which='SA',tol=1e-11,v0=np.random.default_rng(278).normal(size=M.shape[0]))
    err=np.linalg.norm(M@V[:,0]-w[0]*V[:,0])
    assert err<1e-8 and w[0]>-1e-9
    return w[0],V[:,0],w[1]-w[0],err

times=np.linspace(0,8,81)
angles=np.arange(4)*np.pi/2
def scan(a,b):
    # Project onto the phased balanced output. Each input amplitude
    # already includes the initial 1/sqrt(2).
    p=abs(a[:,None]+np.exp(1j*angles)*b[:,None])**2/2
    cross=(p[:,0]-p[:,2]+1j*(p[:,3]-p[:,1]))/4
    assert max(abs(cross-a.conj()*b/2))<1e-10
    y=np.unwrap(np.angle(cross))
    slope,offset=np.polyfit(times,y,1)
    vis=2*abs(cross)/p.mean(1)
    peak=p.mean(1)+2*abs(cross)
    assert max(peak)<1+1e-8 and max(vis)<1+1e-8
    return p,y,vis,peak,slope,offset,max(abs(y-offset-slope*times))
