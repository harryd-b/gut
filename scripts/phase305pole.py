"""Outgoing linear resonance about a moving winding. Midpoint transfer."""
from phase305 import solve,np,mu,save
from scipy.optimize import root

def match(sol,v,H,n):
    x=np.arange(-H*n,H*n)/n+.5/n
    f,r,l,b=sol.sol(abs(x))
    f=np.where(x<0,2*np.pi-f,f)
    N=np.exp(l)
    p=-v*r/N
    U=.5*(p*p+r*r)+1-np.cos(f)
    D=1-v*v
    I=np.eye(4)
    def determinant(w,check=False):
        iw=1j*w
        # Columns are angle, angle flux, log lapse, clock flux.
        u,a,z,c=I[:,:,None]
        du=(a+iw*v*u/N-(N*r-v*p)*z)/(N-v*v/N)
        j=-(iw*u+v*du)/N-p*z
        dz=(c+iw*v*z)/D
        h=-iw*z-v*dz
        da=-iw*j+N*(np.cos(f)*u+np.sin(f)*z)
        dc=-iw*h+mu**2*z+.05*N*(U*z+p*j+r*du+np.sin(f)*u)
        mat=np.array([du,da,dz+0*N,dc]).transpose(2,0,1)/(2*n)
        prop=np.linalg.solve(I-mat,I+mat)
        def advance(P,Y):
            while len(P)>1:
                if len(P)%2:
                    Y=P[0]@Y
                    P=P[1:]
                P=P[1::2]@P[::2]
            return P[0]@Y
        # Closed angle channel, outgoing clock channel.
        load=np.array([[1,0],[-np.sqrt(D-w*w+0j),0],
                       [0,1],[0,1j*np.sqrt(w*w-D*mu*mu+0j)]])
        right=advance(np.linalg.inv(prop[len(x)//2:][::-1]),load)
        left=advance(prop[:len(x)//2],load*np.array([[1],[-1],[1],[-1]]))
        R=np.column_stack([left,right])
        if check:
            Q=np.column_stack([np.linalg.qr(a)[0] for a in (left,right)])
            return np.linalg.svd(Q,compute_uv=False)[-1]
        return np.linalg.det(R)*np.exp(-2*H*np.sqrt(D-w*w+0j)/D)
    def find(guess):
        def fn(z):
            d=determinant(complex(*z))
            return [d.real,d.imag]
        res=root(fn,[guess.real,guess.imag],tol=1e-10)
        w=complex(*res.x)
        return w,determinant(w,True)
    return find

if __name__=='__main__':
    sol=None
    guess=.95-.01j
    rows=[]
    last=None
    for i in range(51):
        v=i/100
        sol=solve(v,.05,sol)
        start=guess
        if last is not None:guess+=guess-last
        last=start if i else None
        for H,n in ([(10,32),(16,32),(16,64),(20,64),(16,128)] if i%5==0 else [(10,32)]):
            w,err=match(sol,v,H,n)(guess)
            print(v,H,n,w,err,flush=True)
            assert err<1e-6 and mu*np.sqrt(1-v*v)<w.real<np.sqrt(1-v*v) and -.2<w.imag<0
            guess=w
            rows.append(dict(v=v,H=H,n=n,frequency=w.real,decay=-w.imag,residual=err))
        save('resonance',rows)
