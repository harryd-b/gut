"""Conformal matter metric with a flat canonical log-lapse field."""
from phase306 import np,save,root
from scipy.integrate import solve_bvp,simpson
g=.05
mu=.6
def profile(v,old=None):
    def ode(x,y):
        f,r,l,b=y
        D=1-v*v
        return np.array([r,np.exp(2*l)*np.sin(f)/D,b,(mu**2*l+2*g*np.exp(2*l)*(1-np.cos(f)))/D])
    x=np.linspace(0,40,501)
    guess=old.sol(x) if old else np.array([4*np.arctan(np.exp(x)),2/np.cosh(x),0*x,0*x])
    sol=solve_bvp(ode,lambda a,b:[a[0]-np.pi,a[3],b[0]-2*np.pi,b[2]],x,guess,tol=2e-8,max_nodes=12000)
    assert sol.success
    return sol

def measure(sol,v):
    x=np.linspace(0,40,16001)
    f,r,l,b=sol.sol(x)
    K=r*r+b*b/g
    E=2*simpson(.5*(1+v*v)*K+np.exp(2*l)*(1-np.cos(f))+.5*mu**2*l*l/g,x=x)
    P=2*v*simpson(K,x=x)
    return dict(v=v,E=E,P=P,lapse=np.exp(l[0]),slope=r[0],residual=max(sol.rms_residuals))

def match(sol,v,H,n,guess):
    # First-order flux variables in the original comoving coordinate.
    x=np.arange(-H*n,H*n)/n+.5/n
    f,r,l,b=sol.sol(abs(x))
    f=np.where(x<0,2*np.pi-f,f)
    N2=np.exp(2*l)
    U=1-np.cos(f)
    D=1-v*v
    I=np.eye(4)
    def determinant(w,check=False):
        iw=1j*w
        u,a,z,c=I[:,:,None]
        du=(a+iw*v*u)/D
        dz=(c+iw*v*z)/D
        da=iw*(iw*u+v*du)+N2*(np.cos(f)*u+2*np.sin(f)*z)
        dc=iw*(iw*z+v*dz)+mu**2*z+2*g*N2*(np.sin(f)*u+2*U*z)
        mat=np.array([du+0*x,da,dz+0*x,dc]).transpose(2,0,1)/(2*n)
        prop=np.linalg.solve(I-mat,I+mat)
        def advance(P,Y):
            while len(P)>1:
                if len(P)%2:
                    Y=P[0]@Y
                    P=P[1:]
                P=P[1::2]@P[::2]
            return P[0]@Y
        load=np.array([[1,0],[-np.sqrt(D-w*w+0j),0],
                       [0,1],[0,1j*np.sqrt(w*w-D*mu*mu+0j)]])
        right=advance(np.linalg.inv(prop[len(x)//2:][::-1]),load)
        left=advance(prop[:len(x)//2],load*np.array([[1],[-1],[1],[-1]]))
        if check:
            Q=np.column_stack([np.linalg.qr(a)[0] for a in (left,right)])
            return np.linalg.svd(Q,compute_uv=False)[-1]
        return np.linalg.det(np.column_stack([left,right]))*np.exp(-2*H*np.sqrt(D-w*w+0j)/D)
    def fn(z):
        d=determinant(complex(*z))
        return [d.real,d.imag]
    res=root(fn,[guess.real,guess.imag],tol=1e-10)
    w=complex(*res.x)
    return w,determinant(w,True)

if __name__=='__main__':
    sol=None
    guess=.99-.005j
    last=None
    rows=[];clocks=[]
    for i in range(81):
        v=i/100
        sol=profile(v,sol)
        if i%10==0:
            data=measure(sol,v)
            if not i:rest=data
            data.update(invariant=(data['E']**2-data['P']**2)/rest['E']**2,
                        width=rest['slope']/data['slope'],sr=np.sqrt(1-v*v))
            rows.append(data)
        pred=guess if last is None else 2*guess-last
        last=guess
        for H,n in ([(12,64),(18,64),(18,128),(18,256)] if i%10==0 else [(12,64)]):
            w,err=match(sol,v,H,n,pred)
            if not (err<1e-6 and mu*np.sqrt(1-v*v)<w.real<np.sqrt(1-v*v) and -.05<w.imag<0):
                raise RuntimeError((v,w,err))
            if H==12:guess=w
            pred=w
            if i%10==0:
                clocks.append(dict(v=v,H=H,n=n,w=w.real,decay=-w.imag,residual=err))
        if i%10==0:
            print(data,clocks[-1],flush=True)
            save('conformal',rows);save('resonance',clocks)
