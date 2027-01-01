"""Phase 334. Axial twists of independent product factors, in Phase 333 units."""
import numpy as np
from scipy.linalg import solve_banded, null_space
from phase333 import S, gram, neutral, charge, save, out as previous

out = previous.parent/'phase334'
out.mkdir(exist_ok=True)
pi = np.pi
orders = dict(forward=np.arange(10), reverse=np.arange(9,-1,-1),
              middle=np.roll(np.arange(10),4), shuffle=np.random.default_rng(334).permutation(10))
sign = S[:,1:]*np.sign(gram[1:,1])
s = S[:,1]
assert np.array_equal(sign.sum(axis=1),4*s)


def variations(f,order):
    # f has shape (radius,site,factor). Prefix sums in the chosen order.
    left = np.zeros_like(f)
    t = f.sum(axis=2)
    for i,j in zip(order,order[1:]):
        left[:,:,j] = left[:,:,i]+f[:,:,i]
    z = np.sin(f)*np.sin(2*left+f-t[:,:,None])
    w = np.zeros((*f.shape,10))
    for p,i in enumerate(order):
        for j in order[p+1:]:
            between = left[:,:,j]-left[:,:,i]-f[:,:,i]
            w[:,:,i,j] = w[:,:,j,i] = -np.sin(f[:,:,i])*np.sin(f[:,:,j])*np.cos(
                t-f[:,:,i]-f[:,:,j]-2*between)
        w[:,:,i,i] = np.sin(f[:,:,i])*np.sin(t-f[:,:,i])
    assert np.max(abs(z.sum(axis=2)))<1e-12 and np.max(abs(w.sum(axis=3)))<1e-12
    return z,w


def response(source,r,A,N,dy,m):
    # Dirichlet cutoffs. The integrated weak operator acts on the dipole potential.
    edge = np.sqrt((r/A)[1:]*(r/A)[:-1])/dy
    ab = np.zeros((3,len(r)-2))
    ab[0,1:] = ab[2,:-1] = -edge[1:-1]
    ab[1] = edge[:-1]+edge[1:]+(dy*r*(2+(m*r)**2)/(A*N))[1:-1]
    b = source[1:-1].reshape(len(r)-2,-1)*dy
    v = solve_banded((1,1),ab,b).reshape(len(r)-2,-1,source.shape[-1])
    return np.einsum('rsi,rsj->ij',v,b.reshape(v.shape))/(3*v.shape[1])


def test(sol,hi,n,order,twist=False):
    y,dy = np.linspace(np.log(.0002),np.log(hi),n+1,retstep=True)
    r = np.exp(y)
    F,u,H,v,V,h,C,a = sol.sol(y)
    A,N = np.exp(a),1-C
    T = F+3*H
    angles = np.column_stack([F]+[H]*9)
    z,w = variations(angles[:,None,:]*sign,order)
    dip = (4/pi*np.sin(T)*(u+3*v))[:,None,None]*z
    local = (4/(3*pi)*A*(charge(T)+h)*np.sin(T)/r)[:,None,None]*w.mean(axis=1)
    floor = np.linalg.eigvalsh(local).min()
    if twist:
        # Compact log-radius hats plus the full set of rigid turns.
        nodes = np.linspace(-4,2,13)
        hats = np.maximum(0,1-abs(y[:,None]-nodes)/.5)
        basis = np.column_stack([np.ones_like(y),hats])
    else:
        basis = np.ones((len(y),1))
    D = np.diff(basis,axis=0)/dy
    cost = (2/3*r*A*N)[:,None]*np.sin(angles)**2
    stiff = dy*np.einsum('ri,rj,ra,ab->iajb',D,D,(cost[1:]+cost[:-1])/2,np.eye(10),optimize=True)
    local[[0,-1]] *= .5
    L = dy*np.einsum('ri,rj,rab->iajb',basis,basis,local,optimize=True)
    d = (basis[:,None,:,None]*dip[:,:,None,:]).reshape(len(r),12,-1)
    mean = d.mean(axis=1,keepdims=True)
    P = response(d-mean,r,A,N,dy,1)
    M = response(mean,r,A,N,dy,0)
    B = (L+stiff).reshape(P.shape)
    common = np.zeros(len(P))
    common[:10] = 1
    Q = null_space(common[None,:])
    for matrix in (B,P,M):
        assert np.max(abs(matrix@common))<1e-10
    def low(X):
        return np.linalg.eigvalsh(Q.T@X@Q)[0]/(4*pi)
    eig,U = np.linalg.eigh(Q.T@(B+P+M)@Q/(4*pi))
    mode = Q@U[:,0]
    moment = np.trapezoid(r[:,None]*mean[:,0,:],x=y,axis=0)/3
    return [low(B),low(B+P),eig[0],eig[-1],np.linalg.norm(M)/(4*pi),floor],mode,moment


def check(sol,order):
    # Independent angular quadrature of the full product Jacobian.
    mu,weight = np.polynomial.legendre.leggauss(16)
    y = np.linspace(-2.8,.4,13)
    F,u,H,v = sol.sol(y)[:4]
    f = np.column_stack([F]+[H]*9)[:,None,:]*sign
    df = np.column_stack([u]+[v]*9)[:,None,:]*sign
    direction = np.cos(np.arange(10)*1.3)
    def density(eps):
        def product(angle,m):
            w,x,p,z = 1,0,0,0
            rho = np.sqrt(1-m*m)
            for i in order:
                t = angle[:,:,i,None]
                a,b = np.cos(t),np.sin(t)
                X,Y,Z = b*rho*np.cos(eps*direction[i]),b*rho*np.sin(eps*direction[i]),b*m
                w,x,p,z = (w*a-x*X-p*Y-z*Z,w*X+x*a+p*Z-z*Y,
                           w*Y+p*a+z*X-x*Z,w*Z+z*a+x*Y-p*X)
            return w,z
        step = 1e-20j
        wy,zy = [a.imag/step.imag for a in product(f+step*df,mu)]
        wm,zm = [a.imag/step.imag for a in product(f,mu+step)]
        return 2/pi*(wy*zm-wm*zy)
    z,_ = variations(f,order)
    first = (4/pi*np.sin(F+3*H)*(u+3*v))[:,None]*(z@direction)
    def cap(t):
        a = f+t*df
        return 4/(3*pi)*np.sin(a.sum(axis=2))*(
            direction@variations(a,order)[1]@direction)
    second = (cap(1e-5)-cap(-1e-5))/2e-5
    e = .0004
    plus,minus = density(e),density(-e)
    err1 = np.max(abs((plus-minus)/(2*e)-first[:,:,None]*mu))
    err2 = np.max(abs((plus+minus-2*density(0))@weight/(2*e**2)-second))
    assert max(err1,err2)<2e-6,(err1,err2)
    return err1,err2


def run():
    rows,checks,modes,moments = [],[],[],[]
    for hi,n,tol in [(40,800,1e-6),(80,1600,5e-8)]:
        for k,sol in neutral(.004/hi,hi,tol):
            for name,order in orders.items():
                checks.append([hi,k,name,*check(sol,order)])
                for twist in (False,True):
                    values,mode,moment = test(sol,hi,n,order,twist)
                    rows.append([hi,k,name,int(twist),*values])
                    if not twist:
                        modes.append([hi,k,name,*mode])
                        if k==0:
                            moments.append([hi,name,np.linalg.norm(moment),abs(moment@mode),*moment])
    save(out,'dipole','outer order maximum softest '+' '.join('X'+str(i) for i in range(1,11)),moments)
    m = np.array([row[2:] for row in moments])
    np.testing.assert_allclose(m[:4],m[4:],rtol=.001,atol=1e-8)
    np.testing.assert_allclose(m[4,2:],-m[5,2:],atol=1e-12)
    save(out,'curvatures','outer gravity order twist background direct mean maximum photon_norm local_floor',rows)
    save(out,'jacobian','outer gravity order dipole_error monopole_error',checks)
    save(out,'softest','outer gravity order '+' '.join('X'+str(i) for i in range(1,11)),modes)
    coarse,fine = np.split(np.array([row[4:] for row in rows]),2)
    print('relative drift',np.max(abs(coarse[:,:4]/fine[:,:4]-1),axis=0))
    print('local floor',fine[:,-1].min())
    assert np.min(fine[:,:3])>0 and np.min(fine[:,-1])>-1e-12
    np.testing.assert_allclose(coarse[:,:4],fine[:,:4],rtol=.02)
    np.testing.assert_allclose(fine[::8],fine[2::8],atol=1e-12)


if __name__=='__main__':
    run()
