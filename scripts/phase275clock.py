"""Local modular support, shared-link rephasing and an imposed rate profile."""
from phase275base import lowest,save
from phase272ladder import ladder_blocks
from phase271base import joint,parts
import numpy as np
from scipy.sparse import coo_matrix,diags,eye,kron,csr_matrix

L=4
A,_=ladder_blocks(L)
N=len(A.v)
spin=np.arange(2**L)
bits=(spin[:,None]>>np.arange(L))&1
base=joint(*parts(A),np.pi/4,1)
def warped(rate):
    face=(rate+np.roll(rate,-1))/2
    link=np.stack([face,face,rate],axis=1).ravel()
    p=np.r_[face,link][A.h]
    r=p*np.minimum(1,A.ratio);s=p*np.minimum(1,1/A.ratio)
    T=coo_matrix((-np.sqrt(r*s),(A.j,A.i)),shape=(N,N)).tocsr()
    H=T+T.T+diags(np.bincount(A.i,r,N)+np.bincount(A.j,s,N))
    M=joint(H,[f*t for f,t in zip(face,moves)],np.pi/4,1)
    return M+kron(diags(2*bits@(face-1)),eye(N),format='csr')
_,moves=parts(A)
assert np.linalg.norm((base-warped(np.ones(L))).data)<1e-10
def reduce(v,j,keepCharge):
    ix=lambda t:(t%L)*3
    inside=[ix(j-1),ix(j-1)+1,ix(j),ix(j)+1,ix(j)+2,ix(j+1)+2]
    outside=np.delete(A.F,inside,axis=1)
    other=np.delete(A.Q,[2*j,2*j+1],axis=1) if keepCharge else A.Q
    def codes(X):
        return np.unique((X+1)@3**np.arange(X.shape[1]),return_inverse=True)[1]
    a=codes(A.F[:,inside]);b=codes(np.column_stack([outside,other]))
    first=np.unique(a,return_index=True)[1]
    rho=np.zeros((len(first),)*2)
    for w in v.reshape(-1,N):
        R=csr_matrix((w,(a,b)))
        rho+=(R@R.T).toarray()
    assert abs(np.trace(rho)-1)<1e-9
    F=A.F[:,inside].astype(float)
    grad=(A.Q[:,2*j]-A.Q[:,2*j+1])/np.sqrt(8)
    curl=(F[:,2]-F[:,3]-F[:,4]+F[:,5])/2
    assert np.all(grad[first][a]==grad) and np.all(curl[first][a]==curl)
    return np.linalg.eigh(rho),first,[grad,curl]
rows=[]
cos=np.cos(2*np.pi*np.arange(L)/L)
# The Phase 265 diagonal W commutes with the flux probes. Check one transformed
# Hamiltonian-vector product and all centred moments below by unitary transport.
times=np.stack([(cos+np.roll(cos,-1))/2]*2+[cos],axis=1).ravel()
W=np.tile(np.exp(1j*np.log(2)*(A.F**2@times)),len(spin))
for amp in [0,.5]:
    rate=1+amp*cos
    H=base if not amp else warped(rate)
    E,v=lowest(H)
    assert np.linalg.norm(W*(H@(W.conj()*(W*v)))-E*W*v)<1e-8
    for j in range(L):
        for keep in [0,1]:
            (p,U),first,fields=reduce(v,j,keep)
            assert p.min()>-1e-10
            for idx,f in enumerate(fields):
                X=np.tile(f,len(spin))*v
                X-=v*(v@X)
                Y=H@X-E*X
                assert np.linalg.norm(W*(H@(W.conj()*(W*X)))-E*W*X-W*Y)<1e-8
                power=X@X
                hrate=np.linalg.norm(Y)/np.sqrt(power)
                M=U.T@(f[first,None]*U)
                for cutoff in [1e-14,1e-12,1e-10]:
                    ok=p>cutoff
                    K=-np.log(p[ok])
                    leak=np.sum(p[ok,None]*M[ok][:,~ok]**2)
                    speed2=np.sum(p[ok,None]*(M[ok][:,ok]*(K[:,None]-K))**2)
                    krate=np.sqrt(speed2/power)
                    rows.append([amp,j,rate[j],keep,idx,cutoff,E,len(p),ok.sum(),power,leak/power,hrate,krate])
        print(amp,j,flush=True)
save('clocks','amplitude,cell,rate,keepCharge,field,cutoff,E,dim,rank,power,leakFraction,Hrate,Krate',rows)
