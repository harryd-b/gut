"""Compact integer modes. Source overlaps from a null generator and determinants."""
from phase283current import root,save
from math import gcd
from functools import reduce
from scipy.linalg import eigh
from scipy.integrate import simpson
import numpy as np

def paired():
    rows=[]
    for D in range(2,129,2):
        for u in range(D):
            if (u*u-1)%(2*D):continue
            a=D//gcd(D,u-1);b=D//gcd(D,u+1)
            assert 2*a*b==D and gcd(a,b)==1
            assert np.array_equal(np.array([[a,b],[a,-b]])@np.array([[b,b],[a,-a]]),D*np.eye(2))
            rows.append([D,u,a,b,a*a/D,b*b/D,a*b/D])
    save(root,'shifts','D u a b electric magnetic mixed',rows)

def residue(K,H,B,q):
    n=len(q)
    cof=np.array([(-1)**i*round(np.linalg.det(np.delete(B,i,axis=1))) for i in range(n)],dtype=int)
    idx=reduce(gcd,abs(cof))
    v=cof//idx
    assert np.all(B@v==0)
    z=abs(q@v)
    mass=B.T@H@B
    w,U=eigh(mass,K)
    assert abs(w[0])<1e-10 and min(w[1:])>0
    w[0]=0
    g=(q@U)**2
    total=q@np.linalg.solve(K,q)
    expected=z**2*idx**2*np.linalg.det(H)/(np.linalg.det(K)*np.prod(w[1:]))
    direct=z**2/(v@K@v)
    np.testing.assert_allclose([g[0],expected,sum(g)],[direct,direct,total],rtol=1e-9,atol=1e-11)
    err=0.
    for k in [.25,1.,2.,8.]:
        freq=np.sqrt(k*k+w)
        probe=q@np.linalg.solve(k*k*K+mass,q)
        predicted=direct/k**2+sum(g[1:]/(k*k+w[1:]))
        tau=np.linspace(0,1,1001)
        G=np.cosh(np.outer(.5-tau,freq))@(g/(2*freq*np.sinh(freq/2)))
        err=max(err,abs(probe-predicted)/probe,abs(simpson(G,x=tau)-probe)/probe)
    assert err<1e-8
    return np.array([idx,z,np.linalg.det(K),np.linalg.det(H),np.prod(w[1:]),total,direct,direct/total,err])
def check(K,H,B,q):
    data=residue(K,H,B,q)
    P=np.eye(len(q),dtype=int);P[0,1]=1;P[-1]*=-1
    R=np.eye(len(H),dtype=int)
    if len(H)>1:R[0,1]=-1
    T=np.linalg.inv(R)
    b=residue(P.T@K@P,T.T@H@T,R@B@P,P.T@q)
    np.testing.assert_allclose(data[:8],b[:8],rtol=1e-8,atol=1e-10)
    return data

if __name__=='__main__':
    paired()
    rows=[]
    def record(label,G,h,a,b):
        result=check(np.linalg.inv(G),np.array([[h]]),np.array([[a,b]]),np.array([1,0]))
        assert result[1]==1 and abs(result[5]-1)<1e-10
        rows.append([label,G[0,1],a,b,*result])
    for c in [0,.5,np.sqrt(.5),np.sqrt(.75),-.5]:
        record('kinetic',np.array([[1.,c],[c,1.]]),1,0,1)
    for a,b in [(7,1),(5,5)]:record('index',np.eye(2),1/50,a,b)
    for a in range(9):record('isotropic',np.eye(2),1/(1+a*a),a,1)
    save(root,'compact','test c a b index charge detK detH massProduct total residue share error',rows)
    ref=np.genfromtxt(root.parent/'phase282'/'modular.csv',delimiter=',',names=True)
    for r in rows[:4]:
        s=round(r[-2],8)
        m=ref[ref['s']==s]
        assert len(m)==9
        k=m['k']
        y=s/k**2+(1-s)/(k**2+1)
        assert np.max(abs(m['chi']-y))<1e-9
    rng=np.random.default_rng(283)
    checks=[]
    for n in range(2,7):
        def metric(n):
            A=rng.normal(size=(n,n))
            return A.T@A+np.eye(n)
        for rep in range(24):
            B=rng.integers(-2,3,size=(n-1,n))
            while np.linalg.matrix_rank(B)<n-1:B=rng.integers(-2,3,size=(n-1,n))
            q=rng.integers(-2,3,size=n)
            if not np.any(q):q[0]=1
            result=check(metric(n),metric(n-1),B,q)
            checks.append([n,rep,*result])
    save(root,'higher','n trial index charge detK detH massProduct total residue share error',checks)
    print(len(checks),max(t[-1] for t in checks))
