"""Project canonical velocities from the Gaussian state and generator."""
import sys
from pathlib import Path
from itertools import product
import numpy as np
from numpy.linalg import norm
from scipy.integrate import solve_ivp
from scipy.linalg import block_diag, expm
from phase161 import save
from phase185_controls import profile, lattice, gaussian

data = Path(__file__).resolve().parents[1]/'data'
R = np.array([[0.,-1.],[1.,0.]])


def check(x,y):
    err = norm(x-y)/max(1.,norm(y))
    if not err < 1e-8:
        raise ValueError(err)
    return err


def modular(V):
    # In canonical coordinates G = -2i arccoth(2i V J).
    n = len(V)//2
    I,Z = np.eye(n),np.zeros((n,n))
    J = np.block([[Z,I],[-I,Z]])
    d,U = np.linalg.eig(2j*V@J)
    assert min(abs(d.real))>1+1e-9 and max(abs(d.imag))<1e-9
    G = (U*(-2j*np.arctanh(1/d)))@np.linalg.inv(U)
    check(G.imag,0.)
    G = G.real
    check(G@V+V@G.T,0.)
    check(G@J+J@G.T,0.)
    return G


def project(V,G):
    n = len(V)//2
    X,H = V[:n,:n],G[:n]
    B = np.linalg.solve(X,(H@V[:,:n]).T).T
    residual = H.copy()
    residual[:,:n] -= B
    check(residual@V[:,:n],0.)
    check(B@X+X@B.T,(G@V+V@G.T)[:n,:n])
    return B,np.trace(residual@V@residual.T)


def transport(V,G,t,swirl=0.):
    n = len(V)//2
    def state(s):
        E = expm(s*G)
        return E@V@E.T
    def rhs(s,y):
        C = state(s)
        B,_ = project(C,G)
        if swirl:
            B += swirl*R@np.linalg.inv(C[:n,:n])
        return (B@y.reshape(n,n)).ravel()
    sol = solve_ivp(rhs,(0,t),np.eye(n).ravel(),method='DOP853',rtol=2e-11,atol=1e-13)
    assert sol.success
    M = sol.y[:,-1].reshape(n,n)
    return M,check(M@V[:n,:n]@M.T,state(t)[:n,:n])


def radial(out):
    sol = profile()
    old = np.genfromtxt(data/'phase184/modular.csv',names=True,delimiter=',')
    rows = []
    for h,wall,free in product((.02,.01,.005),(12,18),(1,0)):
        _,w,U,P = lattice(sol,h,wall,free)
        F = U.T@P
        for width,n in product((.2,.15),(2,3)):
            col = np.array([0,2] if n==2 else [0,1,2])+(4 if width==.15 else 0)
            G,_,_,V,_ = gaussian(w,F[:,col])
            X = V[:n,:n]
            row, = old[(old['step']==h)&(old['wall']==wall)&(old['free']==free)&(old['width']==width)]
            kick = G[n-1,n]
            check(kick,row['pair_velocity' if n==2 else 'triple_velocity'])
            check(modular(V),G)
            B,loss = project(V,G)
            check(B,0.)
            two = (expm(.4*G)@V)[:n,:n]
            gap = norm(two-expm(.4*B)@X)/norm(X)
            assert gap>1e-4
            # Phase exp(i q_1 q_n) shears momentum by L q.
            L = np.zeros((n,n))
            L[0,-1] = L[-1,0] = 1
            T = np.eye(2*n)
            T[n:,:n] = L
            C = T@V@T.T
            rebuilt = modular(C)
            err = check(rebuilt,T@G@np.linalg.inv(T))
            own,_ = project(C,rebuilt)
            fixed,_ = project(C,G)
            check(own,0.)
            check(fixed,G[:n,n:]@L)
            _,flow_err = transport(C,G,.4)
            rows.append([h,wall,free,width,n,kick,norm(B),loss,gap,
                         norm(own),fixed[0,-1],err,flow_err])
    save(out,'radial','h wall free width n kick velocity_norm missing_variance two_time_gap rebuilt_norm fixed_cross conjugacy transport_error',rows)


def physical(out):
    I,Z = np.eye(2),np.zeros((2,2))
    G = np.block([[Z,I],[Z,Z]])
    O = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    old = np.loadtxt(data/'phase189/guidance.csv',delimiter=',',skiprows=1)
    rows = []
    for a,b,t,cross,*_ in old:
        X = (O*np.array([a*a,b*b]))@O.T
        V = block_diag(X,.25*np.linalg.inv(X))
        E = expm(t*G)
        B,_ = project(E@V@E.T,G)
        check(B[0,1],cross)
        M,e = transport(V,G,t)
        check(M,(O*np.hypot(1,t/(2*np.array([a*a,b*b]))))@O.T)
        alt,ae = transport(V,G,t,.5)
        rows.append([a,b,t,B[0,1],abs(B[0,1]-cross),e,ae,norm(M-alt)])
    save(out,'free','sigma_plus sigma_minus t cross phase_error transport_error alternative_error map_difference',rows)
    # Opposite joint phases give the same single-coordinate density matrices.
    rows = []
    for sign in (-1,1):
        L = sign*np.array([[0.,1.],[1.,0.]])
        T = np.block([[I,Z],[L,I]])
        V = T@block_diag(I,.25*I)@T.T
        B,_ = project(V,G)
        check(B,L)
        for j in range(2):
            idx = [j,j+2]
            marginal = V[np.ix_(idx,idx)]
            check(marginal,np.diag([1.,1.25]))
            reduced,_ = project(marginal,modular(marginal))
            check(reduced,0.)
            rows.append([sign,j,*marginal[0],marginal[1,1],reduced.item(),B[j,1-j]])
    save(out,'marginals','sign coordinate qq qp pp local_rate joint_cross',rows)


def rotations(out):
    rows = []
    I = np.eye(2)
    for beta,omega in product((.5,1.,2.),(-.5,0.,.5)):
        plus,minus = .5/np.tanh(beta*(1+np.array([omega,-omega]))/2)
        x,z = (plus+minus)/2,(plus-minus)/2
        V = np.block([[x*I,-z*R],[z*R,x*I]])
        G = modular(V)
        check(G,beta*np.block([[omega*R,I],[-I,omega*R]]))
        B,loss = project(V,G)
        expected = beta*(omega-np.sinh(beta*omega)/np.sinh(beta))
        check(B,expected*R)
        M,e = transport(V,G,1.)
        check(M,expm(B))
        zero_loss = np.trace(G[:2]@V@G[:2].T)
        check(zero_loss-loss,2*x*expected**2)
        rows.append([beta,omega,x,z,B[1,0],expected,loss,zero_loss,e])
    save(out,'rotation','beta omega variance pq_skew projected expected loss zero_loss transport_error',rows)


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    physical(out)
    rotations(out)
    radial(out)
