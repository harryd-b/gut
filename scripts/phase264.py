"""Open-cube algebra, matrix-element estimators and equal-entropy controls."""
from pathlib import Path
import numpy as np
from phase258ac import basis,parent
root=Path(__file__).resolve().parents[1]/'data'/'phase264'
root.mkdir(parents=True,exist_ok=True)

def read(name):
    return np.loadtxt(root/(name+'.csv'),delimiter=',',skiprows=1)

def save(name,head,rows):
    np.savetxt(root/(name+'.csv'),rows,delimiter=',',header=head,fmt='%.12g',comments='')

def cube():
    algebra=[];states=[];closure=[]
    for d in [0,1]:
        F,edges=basis(2,0,d)
        n=(F**2).sum(1)
        H,v=parent(n,edges,2)
        H=H.toarray()
        J=np.diag(np.diag(H))-H
        D=np.diag(F[:,0].astype(float))
        I=np.eye(len(F))
        groups=np.unique(F[edges[1]]-F[edges[0]],axis=0)
        assert len(groups)==6
        # Six oriented faces sum to zero. A bounded shift around the closed
        # surface may be blocked at an intermediate step.
        from itertools import product
        orientation=next(np.array(x) for x in product([-1,1],repeat=6) if not np.any(x@groups))
        surface=I.copy()
        for j,g in enumerate(groups):
            i,k=edges[:,np.all(F[edges[1]]-F[edges[0]]==g,axis=1)]
            U=np.zeros_like(I)
            U[k,i]=1
            plus=np.all(abs(F+g)<=1,axis=1)
            minus=np.all(abs(F-g)<=1,axis=1)
            assert np.array_equal(U.T@U,np.diag(plus))
            assert np.array_equal(U@U.T,np.diag(minus))
            surface=(U if orientation[j]==1 else U.T)@surface
            B=(U-U.T)/(2j)
            C=(U+U.T)/2
            assert np.allclose(B.conj().T,B)
            err=0
            for b in range(F.shape[1]):
                delta=F[:,b,None]-F[None,:,b]
                err=max(err,np.max(abs(delta*B+1j*g[b]*C)))
            assert err==0
            algebra.append([d,j,len(F),len(i),np.sum(~plus),np.linalg.norm(U.T@U-U@U.T),err])
            if not np.all(g[:4]==1):continue
            def record(label,rho):
                def ev(A):return np.trace(rho@A).real
                SD=ev(D@D)-ev(D)**2
                SB=ev(B@B)-ev(B)**2
                c=ev(C)
                assert abs(abs(np.trace(rho@(D@B-B@D)))-abs(c))<1e-12
                states.append([d,label,SD,SB,c,np.sqrt(max(0,ev(C@C)-c*c)),
                               np.sqrt(SB/SD),np.sqrt(SB/SD)/abs(c) if abs(c)>1e-12 else np.nan])
            record(0,np.diag(v*v))
            for h in [0,1]:
                # Positions on a charged open cube can have odd n.
                sign=(-1.)**((n-d)//2*h)
                psi=sign*v
                t=F[:,:4].sum(1)
                up=plus*np.exp2(-2.-t)*(-1.)**(t*h)
                dn=minus*np.exp2(-2.+t)*(-1.)**(t*h)
                np.testing.assert_allclose(B@psi,1j*(up-dn)*psi/2,atol=1e-13)
                np.testing.assert_allclose(C@psi,(up+dn)*psi/2,atol=1e-13)
                assert np.linalg.norm((sign[:,None]*H*sign)@psi)<1e-11
                record(h+1,np.outer(psi,psi))
            if d==0:
                data=read('../phase263/diagonal')
                for t0,info in enumerate(read('../phase263/completions')):
                    diag=data[data[:,0]==t0]
                    K=np.diag(diag[:,4])-info[1]*(J if not t0 else (J>0))
                    E,V=np.linalg.eigh(K)
                    p=np.exp(E[0]-E);p/=p.sum()
                    rho=(V*p)@V.T
                    np.testing.assert_allclose(rho.diagonal(),v*v,atol=1e-9)
                    assert abs(p@np.log(p)+1.5)<1e-9
                    record(3+t0,rho)
                    np.testing.assert_allclose(states[-1][2:5],read('../phase263/loop')[t0,2:5],atol=1e-9)
        assert np.array_equal(surface,np.diag(np.diag(surface)))
        assert np.array_equal(surface@surface,surface)
        closure.append([d,len(F),np.trace(surface),v@surface@v])
    save('closure','pair,N,returning,weight',closure)
    save('algebra','pair,face,N,moves,blocked,defect,comm_error',algebra)
    save('cube','pair,state,SD,SB,C,C_sd,raw,calibrated',states)
    print(np.round(states,6))

if __name__=='__main__':cube()
