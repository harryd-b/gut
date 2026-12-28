"""Resolve the lowest eight modes, matching eigenvectors only within a fixed block."""
import numpy as np
from scipy.sparse.linalg import eigsh
from scipy.optimize import linear_sum_assignment
from phase272ladder import ladder_blocks
from phase273base import save,read,previous
ref=read('modes',previous)
rows=[]
def solve(K,count):
    w,U=eigsh(K,k=count,which='SA',tol=1e-10,ncv=max(30,2*count+2),
              v0=np.random.default_rng(273).normal(size=K.shape[0]))
    order=w.argsort()
    w=w[order];U=U[:,order]
    # Orthonormalise within any unresolved multiplet.
    U=np.linalg.qr(U)[0]
    err=np.linalg.norm(K@U-U*w,axis=0)
    assert err.max()<1e-7
    return w,U,err

for L,step,rates in [(3,1,[.25,.375,.5,.625,.75,.875,1,1.125,1.25,1.5,2,3,4]),
                     (3,0,[.25,1,4]),(4,1,[.5,1,1.5])]:
    A,matrices=ladder_blocks(L,step*np.pi/4)
    K,B=matrices(0,1,1)
    spin=np.arange(1<<L)
    diag=np.array([2*s.bit_count() for s in range(len(spin))])
    def slope(basis):
        return sum(d*np.asarray(abs(b).power(2).sum(axis=0)).ravel() for d,b in zip(diag,basis))
    from scipy.sparse import diags
    flip=diags(slope(B))
    vac={}
    for g in rates:
        if not step:
            psi=np.zeros((len(B),len(A.v)))
            psi[0]=A.v
            assert np.linalg.norm((K+(g-1)*flip)@(B[0].T@A.v))<1e-10
            vac[g]=(0.,psi)
            continue
        w,V,err=solve(K+(g-1)*flip,1)
        vac[g]=(w[0],np.array([b@V[:,0] for b in B]))
    for m in [0,1]:
        O,C=matrices(m,-1,1)
        shift=diags(slope(C))
        phase=np.exp(2j*np.pi*m*np.arange(L)/L)/np.sqrt(L)
        last=None
        for g in rates:
            E,v=vac[g]
            w,U,err=solve(O+(g-1)*shift,10)
            assert w[0]>E-1e-8
            flux=v*(A.F[:,2::3]@phase)
            orient=sum(phase[j]*(1-2*((spin>>j)&1))[:,None]*v[spin^(1<<j)] for j in range(L))
            weights=[]
            for X in [flux,orient]:
                Y=sum(b.getH()@x for b,x in zip(C,X))
                np.testing.assert_allclose(np.linalg.norm(Y),np.linalg.norm(X),atol=1e-9)
                weights.append(abs(U.conj().T@Y)**2/np.vdot(Y,Y).real)
                assert weights[-1].sum()<1+1e-8
            if step:
                test=ref[(ref['L']==L)&(ref['g']==g)&(ref['m']==m)]
                if len(test):
                    t=test[0]
                    np.testing.assert_allclose([E,w[0]-E,weights[0][0],weights[1][0]],
                        [t['E'],t['gap'],t['flux'],t['orientation']],atol=1e-7)
            prev=np.full(10,-1);score=np.zeros(10)
            if last is not None:
                match=abs(last.conj().T@U)**2
                i,j=linear_sum_assignment(-match)
                prev[j]=i;score[j]=match[i,j]
            last=U
            for i in range(8):
                near=abs(w-w[i])<1e-7
                rows.append([L,step,m,g,i,E,w[i]-E,weights[0][i],weights[1][i],
                             prev[i],score[i],near.sum(),err[i]])
        print(L,step,m,flush=True)
        save('bands','L,step,m,g,rank,vacuum,gap,flux,orientation,previousRank,overlap,multiplicity,residual',rows)
