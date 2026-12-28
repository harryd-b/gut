"""Open cube currents, source differences and conditional modular clocks."""
from phase270base import Space,links,P,save,root
import numpy as np
from scipy.sparse.linalg import eigsh
# A loop-only tilt has a primitive on the closed sector.
edgephi=np.linalg.lstsq(P,np.ones(6),rcond=None)[0]
assert np.max(abs(P@edgephi-1))<1e-12
closed=Space(links,P,y=0)
assert len(closed.v)==69
for theta in [np.pi/4,np.pi/2]:
    W=np.exp(1j*theta*(closed.F@edgephi))
    assert np.linalg.norm(closed.matrix(0,theta).toarray()-W[:,None]*closed.matrix(0).toarray()*W.conj())<1e-11
rows=[];levels=[];clocks=[];sensitivity=[]
def reduce(A,psi,include,cutoff):
    # Subsystem: first four face links, optionally the four site charges.
    # Trace the rest in the tensor product of link and matter records.
    left=(A.F[:,:4]+1)@(3**np.arange(4))
    right=(A.F[:,4:]+1)@(3**np.arange(8))
    if include:
        left+=81*((A.Q[:,:4]+1)@(3**np.arange(4)))
        right+=6561*((A.Q[:,4:]+1)@(3**np.arange(4)))
    else:right+=6561*((A.Q+1)@(3**np.arange(8)))
    # With all four charges retained, crossing links are fixed by the
    # subsystem, so each boundary block is small.
    _,col=np.unique(right,return_inverse=True)
    _,first,row=np.unique(left,return_index=True,return_inverse=True)
    from scipy.sparse import coo_matrix
    M=coo_matrix((psi,(row,col)),shape=(len(first),col.max()+1)).tocsr()
    rho=M@M.getH()
    from scipy.sparse.csgraph import connected_components
    blocks,label=connected_components(abs(rho),directed=False)
    assert abs(rho.diagonal().sum()-1)<1e-10
    eig=[];speed=0.;corr=0j;leak=0.;var=0.
    for b in range(blocks):
        ids=np.flatnonzero(label==b)
        x,R=np.linalg.eigh(rho[ids][:,ids].toarray())
        assert x.min()>-1e-10
        D=R.conj().T@(A.F[first[ids],0,None]*R)
        pos=x>cutoff
        leak+=np.sum(x[pos,None]*abs(D[pos][:,~pos])**2)
        x=x[pos];eig.extend(x)
        delta=np.log(x[None,:])-np.log(x[:,None])
        wt=x[:,None]*abs(D[pos][:,pos])**2
        speed+=np.sum(wt*delta**2)
        corr+=np.sum(wt*np.exp(1j*delta))
        var+=np.sum(wt)
    x=np.array(eig)
    return [len(first),len(x),-x@np.log(x),np.sqrt(speed),leak,var,corr.real,corr.imag]
for d,end in enumerate([0,4,5,6]):
    src=np.zeros(8,int);src[0]+=1;src[end]-=1
    A=Space(links,P,src)
    assert len(A.v)==[37591,29530,28222,27661][d]
    for rate in [1.,.25]:
        init=A.v
        for step in [0,1,2]:
            theta=step*np.pi/4
            H=A.matrix(rate,theta*(A.h<6))
            count=10 if d==0 else 1
            if d and step==0:
                E=0.;psi=A.v
            else:
                # A non-symmetric start also probes nontrivial rotation sectors.
                start=init+.0001*np.random.default_rng(270).normal(size=len(init))
                w,R=eigsh(H,k=count,which='SA',v0=start,tol=1e-12,ncv=44 if d==0 else 20)
                order=np.argsort(w);w=w[order];R=R[:,order]
                E=w[0];psi=R[:,0]
                if not d:
                    if not step:
                        ref=np.loadtxt(root.parent/'phase269/cubelevels.csv',skiprows=1,delimiter=',')
                        ref=ref[ref[:,0]==(2 if rate==1 else 3)]
                        np.testing.assert_allclose(w[:4],np.repeat(ref[:,1],ref[:,2].astype(int))[:4],atol=1e-7)
                    for m,e in enumerate(w):
                        levels.append([rate,step,m,e,e-E,np.linalg.norm(H@R[:,m]-e*R[:,m])])
            init=psi
            residual=np.linalg.norm(H@psi-E*psi)
            assert residual<1e-8 and E>-1e-9
            p=abs(psi)**2
            mask=A.h<6
            curr=2*np.real(np.sum(-1j*np.exp(1j*theta)*psi[A.j[mask]].conj()*psi[A.i[mask]]*
                           np.sqrt(np.minimum(A.ratio[mask],1/A.ratio[mask]))))
            if not d:
                if rate==1 and not step:vac={}
                vac[rate,step]=E
                for include in [0,1]:
                    for cutoff in [1e-14,1e-12,1e-10]:
                        result=reduce(A,psi,include,cutoff)
                        sensitivity.append([rate,step,include,cutoff,*result])
                        if cutoff==1e-12:clocks.append([rate,step,include,*result])
            rows.append([d,rate,step,E,E-vac[rate,step],curr,p@A.n,p@A.N,p@A.Q[:,0],
                        np.abs(p-A.v**2).sum()/2,residual])
            print(d,rate,step,round(E,7),round(curr,7),flush=True)
save('cube','d,rate,step,E,relative,current,links,charges,q0,totalVariation,residual',rows)
save('low','rate,step,index,E,gap,residual',levels)
save('modular','rate,step,include,dimension,rank,entropy,speed,leakage,power,real1,imag1',clocks)
save('support','rate,step,include,cutoff,dimension,rank,entropy,speed,leakage,power,real1,imag1',sensitivity)
