"""Finite quantum parent and independent canonical oscillator controls."""
import csv
from itertools import product,combinations
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal

out=Path(__file__).resolve().parents[1]/'data'/'phase257'
out.mkdir(parents=True,exist_ok=True)


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        wr=csv.writer(stream,lineterminator='\n')
        wr.writerow(header.split())
        wr.writerows(rows)


def cube():
    # Open skeleton of a unit cube: no exterior links, fixed divergences.
    edges=[(i,j) for i in range(8) for j in (1,2,4) if not i&j]
    D=np.zeros((8,len(edges)),int)
    for n,(i,j) in enumerate(edges):
        D[i,n]=1
        D[i+j,n]=-1
    loops=[]
    for i in range(8):
        for j,k in combinations((1,2,4),2):
            if i&(j|k): continue
            l=np.zeros(12,int)
            for index,sign in [((i,j),1),((i+j,k),1),((i+k,j),-1),((i,k),-1)]:
                l[edges.index(index)]=sign
            loops.append(l)
    assert len(loops)==6 and np.max(abs(D@np.array(loops).T))==0
    states=np.array(list(product((-1,0,1),repeat=12)),dtype=np.int8)
    div=states@D.T
    for a in (1,2):
        for end in (0,1,3,7):
            q=np.eye(8,dtype=int)[0]-np.eye(8,dtype=int)[end]
            F=states[(div==q).all(axis=1)]
            index={tuple(f):i for i,f in enumerate(F)}
            weights=np.prod(np.array([a,8-2*a,a])[F+1],axis=1)
            Z=weights.sum()
            if end==0: Z0=Z
            psi=np.sqrt(weights/Z)
            H=np.zeros((len(F),len(F)))
            diag=np.zeros(len(F))
            for i,f in enumerate(F):
                for l in loops:
                    j=index.get(tuple(f+l))
                    if j is None: continue
                    r=min(1.,weights[j]/weights[i])
                    t=min(1.,weights[i]/weights[j])
                    H[i,i]+=r
                    H[j,j]+=t
                    H[i,j]=H[j,i]=-np.sqrt(r*t)
            assert np.linalg.norm(H@psi)<1e-11
            e,U=np.linalg.eigh(H)
            assert e.min()>-1e-11
            zero=e<1e-10
            # Connected one-edge response, verify spectral sum rules.
            O=F[:,0]-(psi**2)@F[:,0]
            vec=O*psi
            spectral=(U.T@vec)**2
            np.testing.assert_allclose([spectral.sum(),e@spectral],[vec@vec,vec@H@vec],atol=1e-12)
            yield a,end,len(F),Z,np.log(Z0/Z),e[0],sum(zero),min(e[~zero]),np.linalg.norm(H@psi),spectral[zero].sum(),e@spectral/spectral.sum()


def oscillator():
    # Discretize in electric momentum p. A=i d/dp, hbar=1.
    # H=(z p^2 - b d^2/dp^2)/2. Use the same z in the Coulomb term.
    for N in (800,1600):
        for z in (.5,1.,2.):
            for L in (16,24):
                for m in (1,2,3,4):
                    k=2*np.sin(np.pi*m/L)
                    b=k*k/z
                    p=np.linspace(-9,9,N+1)[1:-1]
                    dp=p[1]-p[0]
                    E,U=eigh_tridiagonal(z*p*p/2+b/dp**2,np.full(len(p)-1,-b/(2*dp**2)),
                                          select='i',select_range=(0,1))
                    var=(p*p)@(U[:,0]**2)
                    speed=(E[1]-E[0])/k
                    inferred=k/(2*var)
                    if N==1600: assert max(abs(speed-1),abs(inferred/z-1))<.0003
                    yield N,z,L,m,k,var,speed,inferred,z/(4*np.pi),inferred/(4*np.pi)


if __name__=='__main__':
    save('cube','a end size Z entropy_cost E0 zero_count gap residual elastic first_moment',cube())
    save('oscillator','grid z L mode k D_variance speed z_inferred pair_coeff inferred_coeff',oscillator())
