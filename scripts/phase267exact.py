"""Finite-size ground states and independent Hellmann-Feynman integral."""
from pathlib import Path
import numpy as np
from scipy.sparse import diags,eye
from scipy.sparse.linalg import eigsh,expm_multiply
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'/'phase267'
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.13g')
def modes(L,F,pairs,v,M,u):
    # On a ring labelled 0,1,2,3 the two opposite transverse edges
    # run in opposite directions. Each side plaquette joins adjacent rings.
    i,j=pairs
    step=F[j]-F[i]
    sides=np.zeros((L-1,len(v)))
    rings=np.zeros((L,len(v)))
    for x in range(L):
        for side in [-1,0,2] if x<L-1 else [-1]:
            g=np.zeros(F.shape[1],int)
            if side<0:
                g[8*x:8*x+4]=1
                b=rings[x]
            else:
                g[8*x+np.array([side,4+side+1,8+side,4+side])]=[1,1,-1,-1]
                b=sides[x]
            take=np.all(step==g,axis=1)
            assert take.any()
            a,c=i[take],j[take]
            sign=-1 if side==2 else 1
            b[a]+=sign*v[c]/2
            b[c]-=sign*v[a]/2
    vec=[]
    for m in range(1,min(3,L)):
        q=np.pi*m/L
        f=np.cos(q*(np.arange(L)+.5))/np.sqrt(L)
        h=np.sin(q*np.arange(1,L))/np.sqrt(L)
        vec.extend([v*((F[:,0::8]-F[:,2::8])@f),h@sides,np.sqrt(2)*f@rings])
    X=np.array(vec).T
    assert np.max(abs(v@X))<1e-8
    for t,Y in enumerate(expm_multiply(-M,X,start=0,stop=6,num=7)):
        for p in range(0,len(vec),3):
            A=X[:,p:p+3].T@Y[:,p:p+3]
            d,b,l=A.diagonal()
            assert min(d,b,l)>-1e-12
            spectra.append([L,u,1+p//3,t,d,b,l,A[0,1],l/b,abs(A[0,1])/np.sqrt(d*b)])

energies=[];spectra=[];integrals=[]
a,w=np.polynomial.legendre.leggauss(4)
for L in [2,3,4]:
    for start,end in [(0,j) for j in range(L)]+([(1,2)] if L==4 else []):
        F,pairs=basis(L,start,end)
        n=(F**2).sum(1)
        H,v=parent(n,pairs,2)
        logZ=np.log(np.exp2(-n.astype(float)).sum())
        if start==end:base=logZ
        total=prev=0.
        def solve(u):
            M=H+diags(u*n/2)
            if u==0:return M,0.,v
            E,R=eigsh(M,k=1,which='SA',v0=v,tol=2e-11)
            return M,E[0],R[:,0]
        for u in [0,.01,.025,.1,.25]:
            if u:
                mid=(prev+u)/2
                half=(u-prev)/2
                for xi,wi in zip(a,w):
                    z=mid+half*xi
                    _,_,phi=solve(z)
                    val=(phi**2)@n/2
                    total+=half*wi*val
                    integrals.append([L,start,end,u,z,half*wi,val])
            M,E,v=solve(u)
            err=np.linalg.norm(M@v-E*v)
            assert err<1e-8 and abs(total-E)<1e-7
            if end==start:
                if not u:vac={}
                vac[u]=E
                modes(L,F,pairs,v,M-E*eye(len(v)),u)
            if start==0 and end==1:
                if not u:ref={}
                ref[u]=E
            energies.append([L,start,end,len(v),base-logZ,u,E,E-vac[u],E-ref[u] if start!=end else np.nan,
                             (v**2)@n/2,total,abs(total-E),err])
            prev=u
        print(L,start,end,flush=True)
save('sectors','L,start,end,dimension,info,u,E,minusVac,minusEdgePair,derivative,integral,error,residual',energies)
save('nodes','L,start,end,upper,u,weight,derivative',integrals)
save('open','L,u,m,t,D,T,longitudinal,mixed,ratio,overlap',spectra)
