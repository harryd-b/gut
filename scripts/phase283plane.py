"""Additional test. Compatible symplectic metrics on a marked plane and its extension."""
from phase283compact import check,root,save
import numpy as np
from scipy.linalg import block_diag
J=np.array([[0.,1.],[-1.,0.]])
O=block_diag(J,J)
X=np.diag([1.,-1.])
U=np.eye(4)[:,:2]
def audit(c):
    K=np.linalg.inv([[1.,c],[c,1.]])
    d=np.sqrt(np.linalg.det(K))
    a,b=np.linalg.eigh(K/d)
    S=(b*np.sqrt(a))@b.T
    assert abs(np.linalg.det(S)-1)<1e-10
    T=block_diag(S,np.eye(2))
    E=np.sqrt(max(0,d*d-1))*X
    M=T.T@np.block([[d*np.eye(2),E],[E,d*np.eye(2)]])@T
    assert np.min(np.linalg.eigvalsh(M))>0
    star=np.linalg.solve(M,O)
    assert np.max(abs(star@star+np.eye(4)))<1e-9
    assert np.max(abs(U.T@M@U-K))<1e-9
    assert np.max(abs(U.T@O@U-J))<1e-12
    R=U@np.linalg.solve(K,U.T@M)
    cos=[]
    for z in [[1.,0.],[0.,1.],[2.,-3.]]:
        u=star@U@z;v=R@u
        cos.append((v@M@v)/(u@M@u))
    result=check(K,np.eye(1),np.array([[0,1]]),np.array([1,0]))
    assert max(abs(np.array(cos)-result[6]))<1e-9
    return [c,np.linalg.det(M),np.linalg.det(K),max(cos),min(cos),result[6],result[6]/(4*np.pi)]
if __name__=='__main__':
    rows=[audit(c) for c in [0,.5,np.sqrt(.5),np.sqrt(.75),.95,-.5]]
    save(root,'plane','c fullDet markedDet projectionMax projectionMin residue coefficient',rows)
    # Exploratory fixed ambient example. Ordered columns are the marked modes.
    ambient=block_diag(J,J,J,J)
    source=np.array([-2,0,0,0,0,1,0,0])
    lock=np.array([[4,0,0,0,-1,-1,0,0]])
    embeddings=[
        np.array([[0,0,0,0,-1,1,0,0],[0,0,0,0,-1,0,0,0]]).T,
        np.array([[1,0,1,1,1,3,6,1],[1,0,1,1,1,2,4,1]]).T]
    data=[]
    for P in embeddings:
        assert np.array_equal(P.T@ambient@P,J)
        q=P.T@source
        B=lock@P
        assert np.array_equal(q,[1,0]) and np.array_equal(B,[[0,1]])
        K=P.T@P
        z=check(K,np.array([[.5]]),B,q)
        v=P[:,0]
        w=ambient@v
        proj=P@np.linalg.solve(K,P.T@w)
        cos2=proj@proj/(w@w)
        assert np.allclose(z[[0,1,4,5]],[1,1,1,1])
        assert abs(.5*cos2-z[6])<1e-12
        data.append([K[0,0],K[0,1],K[1,1],cos2,*z])
    save(root,'embedding','K11 K12 K22 cos2 index charge detK detH massProduct total residue share error',data)
    # Keep the entire ambient dynamics. Does projection preserve the response?
    M=.5*lock.T@lock
    active=np.column_stack([source,lock.ravel()])
    assert np.array_equal(active.T@ambient@active,J)
    rows=[]
    for label,P in zip(['first','second','closed'],embeddings+[active]):
        K=P.T@P
        Q=P@np.linalg.solve(K,P.T)
        outside=np.eye(8)-Q
        q=P.T@source
        B=lock@P
        g=check(K,np.array([[.5]]),B,q)
        leak=np.linalg.norm(outside@source)
        mixing=np.linalg.norm(outside@M@Q)
        err=0
        for k in [.125,.5,1.,2.,8.]:
            full=source@np.linalg.solve(k*k*np.eye(8)+M,source)
            reduced=q@np.linalg.solve(k*k*K+P.T@M@P,q)
            assert abs(full-(.5/k**2+4.5/(k*k+9)))<1e-10
            err=max(err,abs(reduced/full-1))
        if label=='closed':
            assert max(err,mixing,leak)<1e-10
        else:assert min(err,mixing,leak)>1e-5
        rows.append([label,leak,mixing,err,g[5],g[4],g[6],g[1],g[0]])
    save(root,'closure','plane sourceLeak mixing maxRelativeError total massSquared residue charge index',rows)
