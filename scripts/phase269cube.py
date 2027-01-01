"""Enumerate the complete open cube and check the matter current operator."""
import numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh,expm_multiply
root=Path(__file__).resolve().parents[1]/'data'/'phase269'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
links=[(j,(j+1)%4) for j in range(4)]+[(j,j+4) for j in range(4)]+[(j+4,4+(j+1)%4) for j in range(4)]
D=np.array([np.eye(8,dtype='b')[i]-np.eye(8,dtype='b')[j] for i,j in links]).T
P=np.zeros((6,12),dtype='b')
P[0,:4]=1;P[5,8:]=1
for j in range(4):
    P[1+j,[j,4+(j+1)%4,j+8,4+j]]=[1,1,-1,-1]
assert not (P@D.T).any()
moves=np.vstack((P,np.eye(12,dtype='b')))
keys=3**np.arange(12)
allF=(np.arange(3**12)[:,None]//keys%3-1).astype('b')
div=allF@D.T
sectors=[];spectra=[];responses=[]
def graph(F,Q):
    codes=(F+1)@keys
    idx=np.full(len(allF),-1)
    idx[codes]=np.arange(len(F))
    edges=[]
    for label,step in enumerate(moves):
        if label>=6 and not np.any(Q):continue
        i=np.flatnonzero(np.max(abs(F+step),axis=1)<=1)
        j=idx[codes[i]+step@keys]
        ok=j>=0
        assert np.array_equal(ok,np.max(abs(Q[i]+D@step),axis=1)<=int(np.any(Q)))
        i=i[ok];j=j[ok]
        assert np.all(F[j]-F[i]==step) and np.all(Q[j]-Q[i]==D@step)
        edges.append(np.stack([i,j,np.full(len(i),label)]))
    return np.concatenate(edges,axis=1)
for d in range(4):
    src=np.zeros(8,dtype='b')
    src[0]+=1;src[[0,4,5,6][d]]-=1
    for mobile in [False,True]:
        keep=np.max(abs(div-src),axis=1)<=int(mobile)
        F=allF[keep];Q=div[keep]-src
        assert not Q.sum(1).any()
        n=(F**2).sum(1);N=(Q**2).sum(1)
        i,j,label=graph(F,Q)
        size=len(F)
        for arm,y,rate in [(0,0,0),(1,.125,1),(2,.5,1),(3,.5,.25)]:
            if bool(y)!=mobile:continue
            logw=-np.log(2)*n+(np.log(y)*N if mobile else 0)
            Z=np.exp(logw).sum()
            v=np.exp(logw/2)/np.sqrt(Z)
            delta=logw[j]-logw[i]
            prop=np.where(label<6,1.,rate)
            r=prop*np.exp(np.minimum(0,delta))
            s=prop*np.exp(np.minimum(0,-delta))
            db=np.max(abs(v[i]**2*r-v[j]**2*s))
            assert db<1e-14
            def Hpart(mask):
                x,z=i[mask],j[mask]
                a,b=r[mask],s[mask]
                B=coo_matrix((-np.sqrt(a*b),(x,z)),shape=(size,size)).tocsr()
                return B+B.T+diags(np.bincount(x,a,size)+np.bincount(z,b,size),dtype=float)
            Hm=Hpart(label>=6)
            H=Hm+Hpart(label<6)
            cc=connected_components(H,directed=False,return_labels=False)
            err=np.linalg.norm(H@v)
            assert err<1e-11
            # The matter current acting on the ground state, up to i and sign.
            J=Hm@(F*v[:,None])
            cont=np.max(abs(H@(Q*v[:,None])-J@D.T))
            assert cont<1e-11
            if d==0:
                if arm==0:vac={}
                vac[arm]=Z
            sectors.append([d,arm,size,len(i),cc,db,err,cont,-np.log(Z/vac[arm]),(v*v)@n,(v*v)@N,(v*v)@Q[:,0]])
            if d:continue
            # Compare normalized first moment of uniform x flux to the
            # accepted matter activity. A plaquette cannot change this sum.
            flux=F[:,4:8].sum(1)/2
            Dv=v*flux
            Jv=J[:,4:8].sum(1)/2
            assert np.max(abs(H@Dv-Jv))<1e-11
            C=np.column_stack([Dv,Jv,v*(N-v**2@N),v*F[:,4]])
            assert np.max(abs(v@C))<1e-10
            if mobile:
                expected=np.sum(v[i]**2*r*(flux[j]-flux[i])**2)
                assert abs(Dv@Jv-expected)<1e-11
            w,Y=eigsh(H,k=12,which='SA',v0=np.random.default_rng(269).normal(size=size),tol=1e-10)
            assert abs(w[0])<1e-10
            for z in np.unique(w.round(8)):
                mask=abs(w-z)<1e-7
                spectra.append([arm,z,mask.sum(),*np.sum((Y[:,mask].T@C)**2,axis=0)])
            for real in [0,1]:
                for it,A in enumerate(expm_multiply((-1j if real else -1.)*H,C,start=0,stop=2,num=5)):
                    if real:np.testing.assert_allclose(A.conj().T@A,C.T@C,atol=1e-10)
                    B=C.T@A
                    responses.append([arm,real,it*.5,*B.diagonal().real,*B.diagonal().imag,B[0,1].real,B[0,1].imag])
            print(arm,size,w[:5],flush=True)
save('sectors','distance,arm,states,edges,components,balance,zeroResidual,continuity,I,links,charges,q0',sectors)
save('cubelevels','arm,E,multiplicityIn12,flux,current,occupation,edge',spectra)
save('cube','arm,real,t,flux,current,occupation,edge,imFlux,imCurrent,imOccupation,imEdge,cross,imCross',responses)
