"""Translation sectors of a one-dimensional charged ring, no plaquettes."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh,expm_multiply
from phase270base import Space,cycle,save
rows=[];spectra=[];responses=[]
for L in [6,8,10,12]:
    A=Space(cycle(L),np.empty((0,L),int))
    N=len(A.v)
    shift=A.idx[(np.roll(A.F,1,axis=1)+1)@A.keys]
    ids=np.arange(N);blocks=[]
    for a in range(L):
        blocks.append(ids);ids=shift[ids]
    orbit=np.array(blocks)
    assert np.array_equal(ids,np.arange(N))
    reps=np.flatnonzero(orbit.min(0)==ids)
    periods=L//np.sum(orbit[:,reps]==reps,axis=0)
    def basis(m):
        take=periods*m%L==0
        T=periods[take]
        x,y=np.nonzero(np.arange(L)[:,None]<T)
        z=orbit[x,reps[take][y]]
        return coo_matrix((np.exp(2j*np.pi*m*x/L)/np.sqrt(T[y]),(z,y)),shape=(N,len(T))).tocsr()
    bases=[basis(m) for m in range(L)]
    assert sum(B.shape[1] for B in bases)==N
    for step in [0,1,2]:
        phase=step*np.pi/4*A.F[A.i,(A.h-1)%L]
        H=A.matrix(1,phase)
        reverse=A.matrix(1,-phase)
        assert np.linalg.norm((reverse-H.conj()).data)<1e-12
        assert np.linalg.norm((H[shift][:,shift]-H).data)<1e-10
        for m,B in enumerate(bases):
            HH=(B.getH()@H@B).tocsr()
            minus=bases[-m]
            assert np.linalg.norm((minus.getH()@reverse@minus-HH.conj()).data)<1e-10
            selected=min(m,L-m)<=2
            count=5 if selected else 1
            w,U=eigsh(HH,k=count,which='SA',v0=np.random.default_rng(270+m).normal(size=len(reps))[:HH.shape[0]],tol=1e-10)
            o=np.argsort(w);w=w[o];U=U[:,o]
            U=np.linalg.qr(U)[0]
            if m==0:
                E=w[0];psi=B@U[:,0]
                assert E>-1e-9
                if not step:assert abs(abs(psi.conj()@A.v)-1)<1e-9
            assert w[0]>E-1e-8
            res=np.linalg.norm(H@(B@U)-(B@U)*w)
            assert res<1e-7
            spectra.append([L,N,step,m,HH.shape[0],w[0],w[0]-E,res])
            if not selected:continue
            label=m if m<=L//2 else m-L
            q=2*np.pi*label/L;k=2*np.sin(q/2)
            z=np.exp(1j*q*np.arange(L))/np.sqrt(L)
            D=A.F@z;Q=A.Q@z
            np.testing.assert_allclose(Q,(1-np.exp(1j*q))*D,atol=1e-12)
            X=psi*(D-abs(psi)**2@D)
            V=B.getH()@X
            assert np.linalg.norm(B@V-X)<1e-9
            S=np.vdot(V,V).real
            weights=abs(U.conj().T@V)**2/S
            gap=w-E
            start=1 if m==0 else 0
            mean=np.vdot(V,HH@V).real/S-E
            rows.append([L,step,label,k,E,S,S*k*k,gap[start],weights[abs(gap-gap[start])<1e-7].sum(),
                         mean,((gap*weights).sum()),weights.sum()])
            for real in [0,1]:
                for t,Y in enumerate(expm_multiply((-1j if real else -1.)*HH,V,start=0,stop=2,num=3)):
                    if real:assert abs(np.linalg.norm(Y)**2-S)<1e-9
                    c=np.vdot(V,Y)*np.exp((1j if real else 1.)*E*t)/S
                    responses.append([L,step,label,real,t,c.real,c.imag])
        print(L,step,N,round(E,6),flush=True)
save('sectors','L,dimension,step,m,sectorSize,minE,gap,residual',spectra)
save('dispersion','L,step,m,k,E0,power,chargePower,gap,weight,mean,partialMoment,captured',rows)
save('ringtime','L,step,m,real,t,Re,Im',responses)
