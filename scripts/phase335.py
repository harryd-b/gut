"""Phase 335. Flat relative translations and target rotations."""
import numpy as np
from scipy.linalg import block_diag, null_space, solve_banded
from phase282core import solve, assess
from phase333 import measure
from phase334 import orders, sign, s, variations, response, pi, neutral, charge, save, previous
from phase333 import qp

out = previous.parent/'phase335'
out.mkdir(exist_ok=True)
Q = null_space(np.ones((1,10)))
P = block_diag(Q,Q)


def form(sol,y,order):
    r = np.exp(y)
    F,u,H,v,V,h = sol.sol(y)[:6]
    T = F+3*H
    flux = charge(T)+h
    src = qp(T)*flux/r**2
    def pack(a,b):
        return np.column_stack([a]+[b]*9)[:,None,:]*sign
    f = pack(F,H)
    # First radial derivative and radial Laplacian of the angles.
    g = pack(u/r,v/r)
    lap = pack(np.sin(2*F)+src,np.sin(2*H)+src/3)/r[:,None,None]**2
    t = f.sum(2)
    st,ct = np.sin(t),np.cos(t)
    ty = (u+3*v)[:,None]*s
    R = r[:,None,None]
    z,w = variations(f,order)
    left = np.zeros_like(f)
    for i,j in zip(order,order[1:]):
        left[:,:,j] = left[:,:,i]+f[:,:,i]
    cross = np.zeros_like(w)
    for p,i in enumerate(order):
        for j in order[p+1:]:
            delta = t+2*(left[:,:,i]-left[:,:,j])+f[:,:,i]-f[:,:,j]
            cross[:,:,i,j] = -np.sin(f[:,:,i])*np.sin(f[:,:,j])*np.sin(delta)
            cross[:,:,j,i] = -cross[:,:,i,j]
    E = np.concatenate([-np.sin(f)*np.cos(2*left+f-t[:,:,None])/R,z],axis=2)
    def pad(x):
        return np.concatenate([x,np.zeros_like(x)],axis=2)
    W = pad(st[:,:,None]*g)
    D = pad(-ct[:,:,None]*g)
    Wy = pad((ct*ty)[:,:,None]*g+st[:,:,None]*(R*lap-2*g))
    d = 2/pi*(-(ct*ty)[:,:,None]*W+st[:,:,None]*Wy+
              2*(st*ty)[:,:,None]*(E-D))
    # Three times the angular mean of the second scalar variation.
    B = np.zeros((*t.shape,20,20))
    B[:,:,:10,:10] = (2*w/R[:,:,:,None]**2-ct[:,:,None,None]*g[:,:,:,None]*g[:,:,None,:]
                        -st[:,:,None,None]*lap[:,:,:,None]*np.eye(10))
    B[:,:,10:,10:] = 2*w
    B[:,:,:10,10:] = 2*cross/R[:,:,:,None]
    B[:,:,10:,:10] = -B[:,:,:10,10:]
    mix = W[:,:,:,None]*(D-4*E)[:,:,None,:]
    b = 2/(3*pi)*(st[:,:,None,None]*B+(mix+mix.swapaxes(2,3))/2)
    L = np.trapezoid((flux/r)[:,None,None]*(s[None,:,None,None]*b).mean(1),x=y,axis=0)
    return L,d,b


def evaluate(L,d,y,photon):
    r = np.exp(y)
    unit = np.ones_like(y)
    mean = d.mean(1,keepdims=True)
    def solve(x,m):
        return response(x,r,unit,unit,y[1]-y[0],m)
    H = (L+solve(d-mean,1)+(solve(mean,0) if photon else 0))/(4*pi)
    H = (H+H.T)/2
    residual = np.max(abs(H@block_diag(np.ones((10,1)),np.ones((10,1)))),axis=0)
    K = P.T@H@P
    A,B,C = K[:9,:9],K[:9,9:],K[9:,9:]
    low = lambda a: np.linalg.eigvalsh(a)[0]
    eig,U = np.linalg.eigh(K)
    mode = P@U[:,0]
    mode *= np.sign(mode[np.argmax(abs(mode))])
    return [low(A),low(C),low(A-B@np.linalg.solve(C,B.T)),eig[0],sum(eig<0),
            np.linalg.norm(mode[:10]),*residual],mode,H


def density(sol,y,order,mode,eps):
    # Direct displaced quaternions. Differentiate their spatial coordinates
    # by complex step, propagating the spline tangent at real log radius.
    mu,weight = np.polynomial.legendre.leggauss(12)
    def product(Y,M):
        r = np.exp(Y[:,None])
        transverse = r*np.sqrt(1-M*M)
        w,x,p,z = 1,0,0,0
        for j in order:
            height = r*M-eps*mode[j]
            radius = np.sqrt(transverse**2+height**2)
            log = np.log(radius)
            index = 0 if j==0 else 2
            angle = sol.sol(log.real.ravel())[index:index+2].reshape(2,*log.shape)
            f = (angle[0]+1j*log.imag*angle[1])[:,:,None]*sign[:,j]
            a,b = np.cos(f),np.sin(f)/radius[:,:,None]
            rot = eps*mode[10+j]
            X,Yp,Z = b*(transverse*np.cos(rot))[:,:,None],b*(transverse*np.sin(rot))[:,:,None],b*height[:,:,None]
            w,x,p,z = (w*a-x*X-p*Yp-z*Z,w*X+x*a+p*Z-z*Yp,
                       w*Yp+p*a+z*X-x*Z,w*Z+z*a+x*Yp-p*X)
        return w,z
    step = 1e-20j
    wy,zy = [a.imag/step.imag for a in product(y+step,mu)]
    wm,zm = [a.imag/step.imag for a in product(y,mu+step)]
    jac = 2/pi*(wy*zm-wm*zy)
    return np.einsum('rms,m->rs',jac,weight/2),np.einsum('rms,m->rs',jac,1.5*weight*mu)


def check(sol,order,mode):
    y = np.linspace(-2.7,.3,19)
    step = .0001
    _,d,_ = form(sol,y,order)
    def second(grid):
        return mode@form(sol,grid,order)[2]@mode
    target = (second(y+step)-second(y-step))/(2*step)
    base = density(sol,y,order,mode,0)[0]
    plus,p = density(sol,y,order,mode,step)
    minus,m = density(sol,y,order,mode,-step)
    return [np.max(abs((p-m)/(2*step)-d@mode)),
            np.max(abs((plus+minus-2*base)/step**2-target))]


def separation(sol,hi,tol):
    # Monopole weak form with zero normal flux at the numerical ends.
    y,dy = np.linspace(np.log(.0002),np.log(hi),80*hi+1,retstep=True)
    r = np.exp(y)
    F,u,H,v,V = sol.sol(y)[:5]
    b = dy*np.column_stack([qp(F+3*H)*(u+3*v),qp(F)*u,qp(H)*v])
    edge = np.sqrt(r[1:]*r[:-1])/dy
    ab = np.zeros((3,len(r)))
    ab[0,1:] = ab[2,:-1] = -edge
    ab[1] = dy*r**3+np.r_[0,edge]+np.r_[edge,0]
    potential = solve_banded((1,1),ab,b)
    together,primary,secondary = (potential*b).sum(0)/(8*pi)
    assert abs(together-b[:,0]@V/(8*pi))<1e-7
    lo = .004/hi
    mass = measure(0,sol,lo,hi)[2]
    isolated = assess(solve(0.,lo,hi,tol),0.,lo,hi)[0]['massRatio']
    return [hi,together,primary,secondary,mass,mass+primary+9*secondary-together,isolated]


def run():
    limits = []
    rows,modes,checks = [],[],[]
    for hi,n,tol in [(40,800,1e-6),(80,1600,5e-8)]:
        sol = next(neutral(.004/hi,hi,tol))[1]
        limits.append(separation(sol,hi,tol))
        y = np.linspace(np.log(.0002),np.log(hi),n+1)
        for name,order in orders.items():
            L,d,_ = form(sol,y,order)
            if name=='forward':
                forward = L,d
            for current in ('mean','direct','paired'):
                if current=='paired':
                    if name!='reverse':
                        continue
                    L0,d0 = forward
                    result,mode,H = evaluate((L+L0)/2,(d+d0)/2,y,True)
                else:
                    result,mode,H = evaluate(L,d,y,current=='mean')
                rows.append([hi,name,current,*result])
                if current=='mean':
                    rotation = H[10:,10:]
                    coupling = H[10:,:10]
                    relax = -Q@np.linalg.solve(Q.T@rotation@Q,Q.T@coupling@Q)
                    shift = Q@np.linalg.eigh(Q.T@H[:10,:10]@Q+Q.T@coupling.T@relax)[1][:,0]
                    vector = np.r_[shift,relax@Q.T@shift]
                    np.testing.assert_allclose(vector@H@vector,result[2],atol=1e-11)
                    for label,vec in [('joint',mode),('relaxed_shift',vector)]:
                        modes.append([hi,name,label,*vec])
                        if hi==80:
                            checks.append([name,label,*check(sol,order,vec)])
                    if name=='forward':
                        original = H
                    if name=='reverse':
                        parity = np.r_[np.ones(10),-np.ones(10)]
                        np.testing.assert_allclose(H,original*np.outer(parity,parity),atol=1e-10)
    save(out,'separation','outer vector_bound vector_primary vector_secondary bound frozen_apart isolated_primary',limits)
    np.testing.assert_allclose(limits[0][1:],limits[1][1:],rtol=1e-5)
    save(out,'curvatures','outer order current shift rotation relaxed_shift joint negatives shift_norm translation_error rotation_error',rows)
    save(out,'modes','outer order mode '+' '.join(key+str(j) for key in ('dx','turn') for j in range(1,11)),modes)
    save(out,'checks','order mode dipole_error monopole_error',checks)
    a,b = np.split(np.array([row[3:] for row in rows]),2)
    print('max errors',np.max(np.array([row[2:] for row in checks]),axis=0))
    print('drift',np.max(abs(a[:,:4]/b[:,:4]-1),axis=0))
    assert np.max(b[:,6])<3e-6 and np.max(b[:,7])<1e-12
    assert max(row[2] for row in checks)<1e-6
    assert max(row[3] for row in checks)<5e-5
    np.testing.assert_allclose(a[:,:4],b[:,:4],rtol=1e-4)


if __name__=='__main__':
    run()
