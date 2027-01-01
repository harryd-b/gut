"""Independent finite sectors, electric constraints, clocks and curl control."""
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'
def save(name,header,rows):
    np.savetxt(root/'phase266'/f'{name}.csv',rows,delimiter=',',header=header,comments='',fmt='%.13g')
rates=np.loadtxt(root/'phase265/rates.csv',delimiter=',',skiprows=1)
checks=[];local=[];electric=[];clocks=[];pull=[]
for L in [2,3,4]:
    for d in range(L):
        F,edges=basis(L,0,d)
        n=(F**2).sum(1)
        H,v=parent(n,edges,2)
        assert np.linalg.norm(H@v)<1e-12
        # Construct the incidence matrix and independent gradient projection.
        links=[]
        for x in range(L):
            links.extend((4*x+j,4*x+(j+1)%4) for j in range(4))
            if x+1<L:links.extend((4*x+j,4*x+4+j) for j in range(4))
        D=np.array([np.eye(4*L)[i]-np.eye(4*L)[j] for i,j in links]).T
        Q=D@F[0].astype(float)
        assert np.max(abs(F@D.T-Q))==0
        grad=D.T@np.linalg.pinv(D@D.T)@Q
        assert np.max(abs(D@grad-Q))<1e-12
        for e,(i,j) in enumerate(links):
            electric.append([L,d,e,i,j,grad[e],(v*v)@F[:,e]])
        # Six face increments sum to zero before enforcing bounds.
        faces=np.zeros((5*L-4,F.shape[1]),int)
        for x in range(L):
            faces[5*x,8*x:8*x+4]=1
            if x+1<L:
                for j in range(4):
                    k=(j+1)%4
                    faces[5*x+1+j,[8*x+j,8*x+4+k,8*x+8+j,8*x+4+j]]=[1,1,-1,-1]
        A=np.zeros((L-1,len(faces)))
        for x in range(L-1):A[x,5*x:5*x+6]=[-1,1,1,1,1,1]
        assert not (A@faces).any()
        def action(t):
            acts=[]
            for g in faces:
                ids=g!=0
                a=F[:,ids]*g[ids]
                def ratio(s):
                    dn=1+2*s*a
                    return (s*a<1).all(1)*np.exp2(-dn.sum(1)/2)*np.exp(-1j*np.log(2)*(dn@t[ids]))
                acts.append(.5j*v*(ratio(1)-ratio(-1)))
            return np.array(acts).T
        flat=action(np.zeros(len(links)))
        Z=(flat@A.T).imag.copy()
        assert np.max(abs(v@Z))<1e-12
        for it,Y in enumerate(expm_multiply(-H,Z,start=0,stop=4,num=5)):
            for x,c in enumerate((Y*Z).sum(0)):
                local.append([L,d,x,it,c,np.linalg.norm(H@v),grad@grad])
        if L!=2:continue
        # Independent dense Markov generator and matrix observables.
        M=np.zeros(H.shape);U=[]
        for g in faces:
            u=np.zeros_like(M)
            for i,f in enumerate(F):
                for s in [-1,1]:
                    j=np.flatnonzero(np.all(F==f+s*g,axis=1))
                    if len(j):
                        M[i,j]=min(1.,2.**float(n[i]-n[j[0]]))
                        if s==1:u[j,i]=1
            U.append(u)
        M-=np.diag(M.sum(1))
        np.testing.assert_allclose(-v[:,None]*M/v,H.toarray(),atol=1e-13)
        B=np.array([(u-u.T)/2j for u in U])
        obs=np.array([np.diag(F[:,4]),B[0],np.einsum('i,ijk->jk',A[0],B)])
        V=(obs@v).T
        np.testing.assert_allclose(V[:,2],1j*Z[:,0],atol=1e-13)
        for alt in [0,1]:
            # Same equilibrium, alternative symmetric edge mobility.
            G=M.copy()
            if alt:
                np.fill_diagonal(G,0)
                G*=1/(1+abs(n[:,None]-n))
                G-=np.diag(G.sum(1))
            H0=-v[:,None]*G/v
            w,R=np.linalg.eigh(H0)
            assert abs(w[0])<1e-12
            W=R.T@V
            for tau in [0,.25,.5,1,2,4,8]:
                exact=W.conj().T@(np.exp(-tau*w)[:,None]*W)
                path=(V*v[:,None]).conj().T@expm(tau*G)@(V/v[:,None])
                rt=W.conj().T@(np.exp(-1j*tau*w)[:,None]*W)
                err=np.max(abs(path-exact))
                realerr=np.max(abs(rt-V.conj().T@expm(-1j*tau*H0)@V))
                assert max(err,realerr)<1e-11
                checks.append([d,alt,tau,w[1],err,realerr,*exact.diagonal().real,rt[2,2].real,rt[2,2].imag])
        for case in [0,1]:
            rate=rates[(rates[:,0]==d)&(rates[:,1]==case),5]
            for kind,T in enumerate([rate*0,.5*rate/np.sqrt(np.mean(rate**2)),.5*(rate/rate.mean()-1)]):
                t=np.array([(T[i]+T[j])/2 for i,j in links])
                phase=np.exp(1j*np.log(2)*(F**2@t))
                P=phase[:,None]*H.toarray()*phase.conj()
                b=obs[2]*phase[:,None]*phase.conj()
                X=b@v
                np.testing.assert_allclose(X,action(t)@A[0],atol=1e-12)
                for tau in [0,1,2,4]:
                    Y=b@(phase*v)
                    passive=np.vdot(Y,expm(-tau*P)@Y)
                    base=np.vdot(Z[:,0],expm(-tau*H.toarray())@Z[:,0])
                    assert abs(passive-base)<1e-11
                    active=np.vdot(X,expm(-tau*H.toarray())@X)
                    clocks.append([d,case,kind,tau,base,passive.real,active.real,abs(passive-base)])
for f in [1,5,7]:
    x,y=np.indices((24,24))
    k=2*np.pi/24
    def delta(a,i):return np.roll(a,-1,i)-a
    def field(t):
        a=np.cos(k*(y-t-.5*np.sin(f*k*x)))
        return delta(delta(a,1),0),-delta(delta(a,0),1)
    p,q=field(0)
    for t in [0,1,2,4,8]:
        r,s=field(t)
        assert np.max(abs(r+s))<1e-12
        pull.append([f,t,np.mean(p*r),np.mean((p+q)*(r+s))])
save('exact','d,alternate,tau,gap,path_error,unitary_error,D,face,defect,real_defect,imag_defect',checks)
save('cells','L,d,cell,tau,defect,residual,gradient_norm2',local)
save('links','L,d,link,start,end,gradient,mean_flux',electric)
save('clocks','d,case,kind,tau,base,passive,active,error',clocks)
save('geometry','f,t,omitted,full',pull)
print('max errors',np.max(np.array(checks)[:,4:6],axis=0))
