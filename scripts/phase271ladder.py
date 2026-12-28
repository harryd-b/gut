"""Full local orientation ladder. Translation acts on links and face spins."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from phase271base import Space,parts,joint,save

rows=[];odd=[]
for L in [3,4]:
    links=[]
    P=np.zeros((L,3*L),dtype='b')
    for j in range(L):
        a=2*j;b=(a+2)%(2*L)
        links.extend([(a,b),(a+1,b+1),(a,a+1)])
        P[j,3*j:3*j+3]=[1,-1,-1]
        P[j,3*((j+1)%L)+2]=1
    A=Space(links,P)
    H,T=parts(A)
    M=joint(H,T,np.pi/4,1)
    N=len(A.v)
    spin=np.arange(2**L)
    rot=(spin*2)%(2**L)+spin//(2**(L-1))
    shift=A.idx[(np.roll(A.F,3,axis=1)+1)@A.keys]
    perm=(rot[:,None]*N+shift).ravel()
    assert (M[perm][:,perm]-M).nnz==0
    ids=np.arange(M.shape[0])
    orbit=[ids]
    for _ in range(1,L):orbit.append(perm[orbit[-1]])
    orbit=np.array(orbit)
    assert np.array_equal(perm[orbit[-1]],ids)
    reps=np.flatnonzero(orbit.min(0)==ids)
    periods=L//(orbit[:,reps]==reps).sum(0)
    total=0
    for m in [0,1,-1]+([2] if L==4 else []):
        q=2*np.pi*m/L
        take=periods*m%L==0
        p=periods[take]
        x,y=np.nonzero(np.arange(L)[:,None]<p)
        z=orbit[x,reps[take][y]]
        val=np.exp(1j*q*x)/np.sqrt(p[y])
        B=coo_matrix((val,(z,y)),shape=(len(ids),len(p))).tocsr()
        total+=len(p)
        if m==0 or 2*m==L:B=B.real
        K=(B.getH()@(M@B)).tocsr()
        assert np.linalg.norm((K-K.getH()).data)<1e-8
        if m==-1:
            assert np.linalg.norm((K-positive.conj()).data)<1e-8
        if m==1:positive=K
        w,R=eigsh(K,k=4,which='SA',tol=2e-10,v0=np.random.default_rng(271).normal(size=len(p)))
        o=w.argsort();w=w[o];R=R[:,o]
        err=np.linalg.norm(K@R-R*w)
        assert err<1e-7
        if m==0:
            E=w[0];psi=(B@R[:,0]).reshape(-1,N)
        assert w[0]>=E-1e-9
        gap=w[int(m==0)]-E
        phases=np.exp(1j*q*np.arange(L))/np.sqrt(L)
        flux=psi*(A.F[:,2::3]@phases)
        orient=sum(phases[j]*1j*(1-2*((spin>>j)&1))[:,None]*psi[spin^(1<<j)] for j in range(L))
        row=[L,m,len(ids),len(p),E,gap,err]
        # Swap legs, reversing rung and plaquette orientation. Both probes are odd.
        swapped=A.F.reshape(-1,L,3)[:,:,[1,0,2]].copy()
        swapped[:,:,2]*=-1
        inv=(spin[:,None]*N+A.idx[(1+swapped.reshape(-1,3*L))@A.keys]).ravel()
        signs=np.repeat([(-1)**a.bit_count() for a in range(len(spin))],N)
        J=(B.getH()@B[inv].multiply(signs[:,None])).tocsr()
        J.eliminate_zeros()
        assert np.all(np.diff(J.indptr)==1)
        assert np.linalg.norm((J@K-K@J).data)<1e-8
        if not m:assert np.linalg.norm(J@R[:,0]-R[:,0])<1e-8
        a=np.arange(len(p))
        pick=a[(a<J.indices)|((a==J.indices)&(J.data.real<0))]
        from scipy.sparse import eye
        U=(eye(len(p),format='csr')-J)[:,pick].tocsr()
        U=U.multiply(1/np.sqrt(np.asarray(abs(U).power(2).sum(0)))).tocsr()
        O=(U.getH()@K@U).tocsr()
        wo,Vo=eigsh(O,k=3,which='SA',tol=1e-10,v0=np.random.default_rng(71).normal(size=O.shape[0]))
        eo=min(wo)
        Wodd=U@np.linalg.qr(Vo[:,abs(wo-eo)<1e-7])[0]
        residual=np.linalg.norm(K@Wodd-eo*Wodd)
        assert residual<1e-7 and eo>=E+gap-1e-8
        probe=[L,m,eo-E,residual]
        for X in [flux,orient]:
            if not m:X-=psi*np.vdot(psi,X)
            X=X.ravel()
            u=B.getH()@X
            assert np.linalg.norm(B@u-X)<1e-9
            power=np.vdot(u,u).real
            assert np.linalg.norm(J@u+u)<1e-8
            probe.append(np.linalg.norm(Wodd.conj().T@u)**2/power)
            W=np.linalg.qr(R[:,abs(w-E-gap)<1e-7])[0]
            row.extend([power,np.linalg.norm(W.conj().T@u)**2/power,np.vdot(u,K@u).real/power-E])
        print(row,flush=True)
        rows.append(row)
        odd.append(probe)
    assert total==len(ids)
    np.testing.assert_allclose(rows[-L+1][5:],rows[-L+2][5:],atol=1e-7)
save('ladder','L,m,states,block,E,gap,residual,flux,fluxFraction,fluxMean,orientation,orientationFraction,orientationMean',rows)
save('odd','L,m,gap,residual,fluxFraction,orientationFraction',odd)
