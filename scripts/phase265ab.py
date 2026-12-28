"""Modular speeds and closure on the Phase 264 open cube."""
from itertools import product
import numpy as np
from phase258ac import basis,parent
from phase265 import read,save
from scipy.linalg import expm

rates=[];closure=[];checks=[]
# Ordered cycle in yz at x=0, four x links, same cycle at x=1.
corners=np.array([[0,0],[1,0],[1,1],[0,1]])
vertices=np.array([[x,y,z] for x in [0,1] for y,z in corners])
links=[(j,(j+1)%4) for j in range(4)]+[(j,j+4) for j in range(4)]+[(j+4,4+(j+1)%4) for j in range(4)]
X=vertices[:,0]-.5
for d in [0,1]:
    F,edges=basis(2,0,d)
    n=(F**2).sum(1)
    H,v=parent(n,edges,2)
    H=H.toarray()
    J=np.diag(np.diag(H))-H
    K=np.diag(-np.log(v**2))
    changes=F[edges[1]]-F[edges[0]]
    steps=np.unique(changes,axis=0)
    signs=next(s for s in product([-1,1],repeat=6) if not np.any(s@steps))
    faces=[];U=[];B=[]
    for g,s in zip(steps,signs):
        face=np.flatnonzero(g)
        faces.append(face)
        i,j=edges[:,np.all(changes==g,axis=1)]
        u=np.zeros_like(H);u[j,i]=1
        U.append(u if s==1 else u.T)
        B.append(s*(u-u.T)/(2j))
    def gibbs(G):
        w=expm(-G)
        return w/np.trace(w)
    cases=[(0,K,gibbs(K)),(1,H,np.outer(v,v))]
    if d==0:
        data=read('../phase263/diagonal')
        for q,info in enumerate(read('../phase263/completions')):
            diag=data[data[:,0]==q]
            G=np.diag(diag[:,4])-info[1]*(J if q==0 else (J>0))
            cases.append((q+2,G,gibbs(G)))
    for code,G,rho in cases:
        assert np.linalg.norm(G@rho-rho@G)<1e-10
        eig,R=np.linalg.eigh(G)
        gap=eig[eig>eig[0]+1e-8].min()-eig[0]
        def norm2(A):
            return np.trace(rho@A.conj().T@A).real
        def rate(A):
            return np.sqrt(norm2(G@A-A@G))/gap
        f_rates=np.array([rate(np.diag(f)) for f in F.T])
        b_rates=np.array([rate(b) for b in B])
        for a in range(8):
            inc=[k for k,e in enumerate(links) if a in e]
            sides=[k for k,face in enumerate(faces) if len(set(inc)&set(face))==2]
            assert len(inc)==len(sides)==3
            rates.append([d,code,a,gap,np.linalg.norm(f_rates[inc])/np.sqrt(3),
                          np.linalg.norm(b_rates[sides])/np.sqrt(3)])
        def evolved(A,s):
            phase=np.exp(1j*s*eig/gap)
            V=(R*phase)@R.T
            return V@A@V.conj().T
        base=norm2(sum(B))
        for t in [0,.125,.25,.5]:
            times=np.array([t*(X[a]+X[b])/2 for a,b in links])
            async_B=[evolved(b,times[face].mean()) for b,face in zip(B,faces)]
            common=norm2(evolved(sum(B),t))
            assert abs(common-base)<1e-10
            closure.append([d,code,t,base,common,norm2(sum(async_B))])
    # Exact shared-edge diagonal transport. Full similarity preserves the
    # spectrum of a surface defect, even on a state that is not stationary.
    P=np.eye(len(F))
    for u in U:P=u@P
    for t in [0,.125,.25,.5]:
        times=np.array([t*(X[a]+X[b])/2 for a,b in links])
        W=np.diag(np.exp(1j*np.log(2)*(F**2@times)))
        transported=[W@b@W.conj().T for b in B]
        product_U=np.eye(len(F))
        for u in U:product_U=(W@u@W.conj().T)@product_U
        np.testing.assert_allclose(product_U,P,atol=1e-12)
        # Compare the signed local estimator used in periodic sampling to direct matrices.
        err=0
        for g,s,b in zip(steps,signs,transported):
            ratios=[]
            for sign in [1,-1]:
                dest=F+sign*g
                dn=dest**2-F**2
                ratios.append(np.all(abs(dest)<=1,axis=1)*np.exp2(-dn.sum(1)/2)*np.exp(-1j*np.log(2)*(dn@times)))
            action=1j*s*(ratios[0]-ratios[1])*v/2
            err=max(err,np.max(abs(b@v-action)))
        assert err<1e-12
        def power(A,rho):
            return np.trace(rho@A@A).real
        diag=np.diag(v*v)
        ref=power(sum(B),diag)
        assert abs(power(sum(transported),diag)-ref)<1e-10
        checks.append([d,t,err,np.trace(product_U).real,ref,power(sum(transported),np.outer(v,v))])
save('rates','pair,case,vertex,gap,flux_rate,loop_rate',rates)
save('closure','pair,case,tilt,flat,common,asynchronous',closure)
save('transport','pair,tilt,error,return_rank,diagonal_power,coherent_power',checks)
print(np.round(np.array(rates)[::4],6))
print(np.round(np.array(closure)[3::4],6))
print(np.round(checks,6))
