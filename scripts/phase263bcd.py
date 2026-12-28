"""Phases 263B-D. Direct algebra and inverse-state tests on the bounded cube."""
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'/'phase263'
root.mkdir(parents=True,exist_ok=True)
def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,fmt='%.12g',comments='')

F,edges=basis(2,0,0)
n=np.abs(F).sum(1)
H,psi=parent(n,edges,2)
H=H.toarray()
pi=psi**2
N=len(F)
I=np.eye(N)
O=np.diag(F[:,0].astype(float))
J0=np.diag(np.diag(H))-H
J1=(J0>0).astype(float)
norm=np.linalg.norm

def center(M):
    return M-I*np.trace(M)/N

def entropy(p):
    p=p[p>1e-14]
    return -p@np.log(p)

def observe(K):
    E=np.linalg.eigvalsh(K)
    gap=E[1]-E[0]
    return [gap,(E[-1]-E[0])/gap,norm(K@O-O@K)/gap]

# A symmetric hopping element defines the reversible rate J_ij psi_j/psi_i.
parents=[]
for j,J in enumerate([J0,J1]):
    M=np.diag((J@psi)/psi)-J
    if j==0: np.testing.assert_allclose(M,H,atol=1e-14)
    R=J*psi[None,:]/psi[:,None]
    balance=pi[:,None]*R
    assert norm(balance-balance.T)<1e-12 and norm(M@psi)<1e-12
    parents.append([j,norm(M@psi),*observe(M)])
save('rates','uniform,null_error,gap,width_per_gap,flux_comm_per_gap',parents)

# Coherent parent restricted to one square, tracing out the other eight links.
_,a=np.unique(F[:,:4],axis=0,return_inverse=True)
_,b=np.unique(F[:,4:],axis=0,return_inverse=True)
X=np.zeros((a.max()+1,b.max()+1))
X[a.ravel(),b.ravel()]=psi
red=X@X.T
e,U=np.linalg.eigh(red)
live=e>1e-12
Q=U[:,live]
Kred=(Q*(-np.log(e[live])))@Q.T
P=Q@Q.T
f=np.diag(np.unique(F[:,:4],axis=0)[:,0].astype(float))
assert abs(np.trace(red)-1)<1e-12
Kd=np.diag(-np.log(pi))
assert norm(center(Kd)-np.log(2)*center(np.diag(n)))<1e-12
save('algebras','case,dim,rank,entropy,comm_on_support,leakage',[
    [0,N,N,entropy(pi),norm(Kd@O-O@Kd),0],
    [1,N,1,0,0,norm((I-np.outer(psi,psi))@O@psi)],
    [2,len(e),live.sum(),entropy(e),norm(Kred@f@P-P@f@Kred),norm((np.eye(len(P))-P)@f@P)]])
save('face','eigenvalue,retained',np.column_stack([e,live]))

# Exact same diagonal, same entropy, distinct symmetric kinetic rules.
# Group equivalent vertices by occupation and neighbor occupation counts.
labels=np.c_[n,*[J1@(n==m) for m in np.unique(n)]]
_,groups=np.unique(labels,axis=0,return_inverse=True)
groups=groups.ravel()
G=groups.max()+1
print('classes',G)
def state(J,x):
    K=np.diag(np.r_[0.,x[:-1]][groups])-np.exp(x[-1])*J
    E,U=np.linalg.eigh(K)
    weights=np.exp(E[0]-E)
    weights/=weights.sum()
    return K,(U*weights)@U.T,weights

def residual(x,J):
    K,rho,p=state(J,x)
    return np.r_[np.log(np.diag(rho)/pi),entropy(p)-1.5]

models=[]; Ks=[]; obs=[]; probes=[]
for j,J in enumerate([J0,J1]):
    start=np.array([n[groups==g][0]*np.log(2) for g in range(1,G)])
    sol=least_squares(residual,np.r_[start,-1.],args=(J,),ftol=1e-13,xtol=1e-13,gtol=1e-13)
    K,rho,p=state(J,sol.x)
    defect=np.max(abs(np.diag(rho)-pi))
    assert defect<1e-8 and abs(entropy(p)-1.5)<1e-8 and p.min()>0
    eig,U=np.linalg.eigh(rho)
    Klog=(U*(-np.log(eig)))@U.T
    assert norm(center(Klog-K))<1e-7
    gap,width,rate=observe(K)
    # Best unrestricted Frobenius fit up to an additive scalar.
    B=np.stack([center(A).ravel() for A in [H,np.diag(n/2)]],axis=1)
    target=center(K).ravel()
    coef=np.linalg.lstsq(B,target,rcond=None)[0]
    err=norm(B@coef-target)/norm(target)
    C=1j*(K@O-O@K)/gap
    rms=np.sqrt(np.trace(rho@C@C).real)
    models.append([j,np.exp(sol.x[-1]),defect,entropy(p),p.min(),gap,width,rate,rms,*coef,err])
    # Uniform momentum of one face, built from its two oriented loop shifts.
    mask=np.all(F[edges[1],:4]-F[edges[0],:4]==1,axis=1)
    shift=np.zeros((N,N))
    shift[edges[1,mask],edges[0,mask]]=1
    B=(shift-shift.T)/(2j)
    assert np.max(abs(B-B.conj().T))<1e-14
    probes.append([j,mask.sum(),np.trace(rho@O@O).real,
                   np.trace(rho@B@B).real,np.trace(rho@(shift+shift.T)).real/2,
                   abs(np.trace(rho@(O@B-B@O)))])
    Ks.append(center(K)/gap)
    for i in range(N):
        obs.append([j,i,groups[i],n[i],K[i,i],rho[i,i],pi[i]])
save('completions','uniform,hopping,diag_error,entropy,min_eig,gap,width_per_gap,comm_per_gap,rms_per_gap,fit_parent,fit_electric,fit_rel_error',models)
save('loop','uniform,transitions,flux2,loop_sine2,loop_cos,bracket',probes)
save('diagonal','uniform,index,group,n,Kii,rhoii,pi',obs)
assert norm(Ks[0]-Ks[1])>1e-4
# Central weights change cross-sector phase only in an enlarged algebra.
S=[]
for w in [.2,.5,.8]:
    p0=np.array([.6,.4])
    p1=np.array([.7,.3])
    K=-np.log(np.r_[(1-w)*p0,w*p1])
    S.append([w,K[1]-K[0],K[3]-K[2],K[2]-K[0]])
save('sectors','pair_weight,vac_gap,pair_gap,intertwiner_gap',S)
for key in ['rates','algebras','completions','sectors']:
    print((root/(key+'.csv')).read_text())
