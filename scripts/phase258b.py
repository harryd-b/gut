"""Periodic two-leg ladder, zero longitudinal flux, exact momentum sectors."""
from phase258ac import np,diags,out,parent,zs,coo_matrix,eigsh,csv


def make(L):
    h=np.array([[-1],[0],[1]],dtype=np.int8)
    for _ in range(1,L):
        h=np.vstack([np.column_stack((part,np.full(len(part),i,np.int8)))
                     for i in (-1,0,1) for part in [h[abs(h[:,-1]-i)<=1]]])
    h=h[abs(h[:,0]-h[:,-1])<=1]
    rung=np.roll(h,1,axis=1)-h
    n=(2*abs(h)+abs(rung)).sum(1)
    keys=3**np.arange(L)
    code=h@keys
    order=np.argsort(code)
    pairs=[]
    for i in range(L):
        start=np.flatnonzero((h[:,i]<1)&(rung[:,i]>=0)&(rung[:,(i+1)%L]<=0))
        end=order[np.searchsorted(code[order],code[start]+keys[i])]
        assert np.all(h[end]-h[start]==np.eye(L,dtype=int)[i])
        pairs.append(np.stack([start,end]))
    shift=order[np.searchsorted(code[order],np.roll(h,1,axis=1)@keys)]
    used=np.zeros(len(h),bool)
    orbits=[]
    for i in range(len(h)):
        if used[i]: continue
        orbit=[]
        j=i
        while not used[j]:
            used[j]=True;orbit.append(j);j=shift[j]
        assert i==j
        orbits.append(orbit)
    def projection(m):
        I=[];J=[];data=[]
        for col,orbit in enumerate(o for o in orbits if len(o)*m%L==0):
            I.extend(orbit); J.extend([col]*len(orbit))
            data.extend(np.exp(2j*np.pi*m*np.arange(len(orbit))/L)/np.sqrt(len(orbit)))
        return coo_matrix((data,(I,J)),shape=(len(h),max(J)+1)).tocsr()
    return n,np.concatenate(pairs,axis=1),rung,[projection(i) for i in range(3)]


def run():
    with (out/'ladder.csv').open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('L dimension a z m k gap speed pole_fraction S moment residual'.split())
        for L in (4,6,8,10,12):
            n,pairs,rung,U=make(L)
            ops=[rung@np.exp(2j*np.pi*m*np.arange(L)/L)/np.sqrt(L) for m in (1,2)]
            for a in (1,2):
                H,ref=parent(n,pairs,a)
                block=[(P.getH()@H@P).tocsr() for P in U]
                costs=[np.real(P.getH()@(n/2*(P@np.ones(P.shape[1])))) for P in U]
                # n is constant on each orbit.
                for z in zs:
                    M=block[0].real+diags(z*costs[0])
                    e,X=eigsh(M,k=1,which='SA',tol=1e-11,v0=(U[0].getH()@ref).real)
                    psi=(U[0]@X[:,0]).real
                    assert np.linalg.norm(H@psi+(z*n/2-e[0])*psi)<1e-8
                    if z==0: assert abs(e[0])<1e-10
                    for m in (1,2):
                        k=2*np.sin(np.pi*m/L)
                        vec=ops[m-1]*psi
                        V=U[m].getH()@vec
                        S=np.vdot(V,V).real
                        assert np.linalg.norm(U[m]@V-vec)<1e-9
                        A=block[m]+diags(z*costs[m]-e[0])
                        if A.shape[0]<100:
                            values,Y=np.linalg.eigh(A.toarray())
                        else:
                            values,Y=eigsh(A,k=5,which='SA',tol=1e-10,v0=V)
                        spectral=abs(Y.conj().T@V)**2/S
                        i=min(np.flatnonzero(spectral>1e-7),key=lambda j:values[j])
                        gap=values[i]
                        pole=spectral[abs(values-gap)<1e-7].sum()
                        error=np.linalg.norm(A@Y[:,i]-gap*Y[:,i])
                        mean=np.vdot(V,A@V).real/S
                        assert gap>0 and error<1e-8 and mean>=gap-1e-7
                        wr.writerow([L,len(n),a,z,m,k,gap,gap/k,pole,S,mean,error])
            f.flush()
            print('ladder',L,len(n),flush=True)


if __name__=='__main__':run()
