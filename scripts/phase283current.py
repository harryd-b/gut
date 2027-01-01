"""Normalised winding current, little group and ordered three-flavour cut."""
from phase219_tree import current,eta,square,run
from phase161 import save
from pathlib import Path
from itertools import product
import numpy as np
from numpy.polynomial.legendre import leggauss
root=Path(__file__).resolve().parents[1]/'data'/'phase283'
root.mkdir(exist_ok=True)
def little():
    k=np.array([1.,0,0,1])
    X=np.array([[0,1,0,0],[1,0,0,-1],[0,0,0,0],[0,1,0,0.]])
    Y=X[[0,2,1,3]][:,[0,2,1,3]]
    R=np.zeros((4,4));R[2,1]=1;R[1,2]=-1
    for A in [X,Y,R]:
        assert np.allclose(A@k,0) and np.allclose(A.T@eta+eta@A,0)
    pairs=[(i,j) for i in range(4) for j in range(i+1,4)]
    def wedge(A):
        z=[]
        for i,j in pairs:
            B=np.zeros((4,4));B[i,j]=1;B[j,i]=-1
            T=A@B+B@A.T
            z.append([T[t] for t in pairs])
        return np.array(z).T
    out=[]
    for rep,(u,v,r) in [('vector',(X,Y,R)),('twoForm',tuple(map(wedge,[X,Y,R])))]:
        for h in [-1,0,1]:
            n=len(u)
            dim=n-np.linalg.matrix_rank(np.vstack([u,v,r-1j*h*np.eye(n)]),tol=1e-10)
            assert dim==int((h==0)==(rep=='vector'))
            out.append([rep,h,dim])
    save(root,'little','representation helicity dimension',out)
def cut(S,n):
    # Dimensionless pair invariants x=s23/S, y=s13/S, z=s12/S.
    a,w=leggauss(n)
    a=(1+a)/2;w=w/2
    tensor=np.zeros((4,4));ward=gram=0.
    for i,j in product(range(n),repeat=2):
        x=a[i];y=(1-x)*a[j];z=1-x-y
        u,v=(1-x)/2,(1-y)/2
        c=1-z/(2*u*v)
        p=np.array([u,0,0,u]);q=np.array([v,v*np.sqrt(1-c*c),0,v*c])
        P=np.sqrt(S)*np.array([p,q,np.array([1.,0,0,0])-p-q])
        assert max(abs(square(t)) for t in P)<1e-11
        weight=S*(1-x)*w[i]*w[j]/(128*np.pi**3)
        for h in range(3):
            J=current(P);K=P.sum(0)
            ward=max(ward,abs(J@eta@K)/S**2)
            gram=max(gram,abs(-square(J)*4*(2*np.pi**2)**2/S**3-x*y*z))
            tensor+=weight*np.outer(J,J)/3
            P=P[:,[0,2,3,1]]
    exact=S**4/((2*np.pi**2)**2*184320*np.pi**3)
    boost=np.eye(4);boost[0,0]=boost[1,1]=1.25;boost[0,1]=boost[1,0]=.75
    k=boost[:,0]*np.sqrt(S)
    err=np.max(abs(boost@tensor@boost.T/exact-(np.outer(k,k)/S-eta)))
    assert max(err,ward,gram)<1e-8
    return [S,n,tensor[1,1],exact,exact/S,err,ward,gram]
if __name__=='__main__':
    run(root)
    little()
    assert np.linalg.norm(current(np.outer([.1,.3,.6],[1.,0,0,1])))<1e-15
    for name in ['tree','cores']:
        read=lambda p:np.loadtxt(p/(name+'.csv'),skiprows=1,delimiter=',')
        np.testing.assert_allclose(read(root),read(root.parent/'phase219'),rtol=1e-7,atol=1e-10)
    rows=[cut(s,n) for s in [.25,1.,4.] for n in [5,12,24]]
    save(root,'cut','S nodes component analytic scalar tensorError ward gram',rows)
    print(rows[4],max(r[5] for r in rows))
