"""Same-cone counterexample and explicit information metrics."""
from phase306 import np,save,k
from phase306loop import g,mu,profile,solve_bvp,simpson
from scipy.optimize import brentq
from scipy.linalg import block_diag

def preferred(v,eta,old):
    def ode(x,y):
        f,r,l,b=y
        D=1-v*v
        return np.array([r,(np.exp(2*l)*np.sin(f)-eta*v*b)/D,b,
           (mu**2*l+2*g*np.exp(2*l)*(1-np.cos(f))+g*eta*v*r)/D])
    x=np.linspace(0,40,501)
    sol=solve_bvp(ode,lambda a,b:[a[0]-np.pi,a[3],b[0]-2*np.pi,b[2]],x,old.sol(x),tol=2e-8,max_nodes=12000)
    assert sol.success
    return sol

def cone():
    rows=[]
    for eta in [0,.5,1.]:
        for sign in [1,-1]:
            sol=profile(0)
            for i in range(9):
                v=sign*i/10
                sol=preferred(v,eta,sol)
                x=np.linspace(0,40,16001)
                f,r,l,b=sol.sol(x)
                I=r*r+b*b/g
                E=2*simpson(.5*(1+v*v)*I+np.exp(2*l)*(1-np.cos(f))+.5*mu**2*l*l/g,x=x)
                P=2*simpson(v*I-eta*l*r,x=x)
                if i==0:
                    E0,P0=E,P
                rows.append(dict(eta=eta,v=v,E=E,P=P,P0=P0,kineticP=P-P0,N0=np.exp(l[0]),
                    invariant=(E**2-(P-P0)**2)/E0**2,energyRatio=E*np.sqrt(1-v*v)/E0))
    save('cone',rows)

def info():
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    Z=np.diag([1,-1])
    gamma=np.array([np.kron(X,np.eye(2)),np.kron(Y,np.eye(2)),np.kron(Z,X),np.kron(Z,Y)])
    def log(a):
        e,Q=np.linalg.eigh(a)
        return (Q*np.log(e))@Q.conj().T
    def rho(u,q,active):
        a=(np.eye(4)+q*np.einsum('i,ijk->jk',u,gamma))/4
        b=a if active==2 else (np.eye(4)+q*gamma[0])/4
        return block_diag(a,b)/2
    rows=[]
    rng=np.random.default_rng(306)
    for active in (1,2):
        cost=lambda q:active*.5*q*np.arctanh(q)
        match=brentq(lambda q:4*np.pi*cost(q)-k,.001,.99)
        for q in (.2,.5,.8,match):
            errors=[]
            for _ in range(32):
                u,d=np.linalg.qr(rng.normal(size=(4,2)))[0].T
                a=rho(u,q,active)
                b=rho(u*np.cos(.1)+d*np.sin(.1),q,active)
                val=np.trace(a@(log(a)-log(b))).real
                errors.append(abs(val-cost(q)*(1-np.cos(.1))))
            assert max(errors)<1e-12
            rows.append(dict(active=active,q=q,entropy=-np.trace(a@log(a)).real,
                stiffnessArea=cost(q),kappaUnitLink=4*np.pi*cost(q),maxError=max(errors),matched=q==match))
    save('information',rows)

if __name__=='__main__':
    cone();info()
