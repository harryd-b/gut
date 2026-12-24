"""Exact Gaussian flow on two nested algebras of smooth radial probes."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm, block_diag, eigh_tridiagonal
from scipy.integrate import simpson
from phase171 import profile, potential, base


def clock(X,Y):
    L = np.linalg.cholesky(X)
    sq,U = np.linalg.eigh(L.T@Y@L)
    nu = np.sqrt(sq)
    assert min(nu)>.5+1e-8
    eps = np.log1p(1/(nu-.5))
    S = L@U
    T = np.linalg.inv(S)
    A = (S*(eps/nu))@S.T
    B = T.T@(eps[:,None]*nu[:,None]*T)
    zero = np.zeros_like(A)
    J = np.block([[zero,np.eye(len(X))],[-np.eye(len(X)),zero]])
    G = np.block([[zero,A],[-B,zero]])
    cov = block_diag(X,Y)
    flow = expm(.4*G)
    np.testing.assert_allclose(flow@cov@flow.T,cov,atol=1e-10)
    np.testing.assert_allclose(flow@J@flow.T,J,atol=1e-10)
    exact = (S*(np.sin(.4*eps)/nu))@S.T
    np.testing.assert_allclose(flow[:len(X),len(X):],exact,atol=1e-12)
    return G,eps


def memory(G):
    # Retain only the original pair, with zero initial shift of the middle probe.
    order = [0,2,3,5,1,4]
    matrix = G[np.ix_(order,order)]
    A,B = matrix[:4,:4],matrix[:4,4:]
    C,D = matrix[4:,:4],matrix[4:,4:]
    kick = np.eye(6)[:,2]
    t = np.linspace(0,2,401)
    history = np.array([expm(matrix*s)@kick for s in t])
    for i in (80,200,400):
        s = t[:i+1]
        kernel = np.array([B@expm(D*(t[i]-u))@C for u in s])
        feedback = simpson(np.einsum('nij,nj->ni',kernel,history[:i+1,:4]),x=s,axis=0)
        direct = A@history[i,:4]
        exact = (matrix@history[i])[:4]
        error = max(abs(direct+feedback-exact))
        assert error<1e-8
        yield [t[i],history[i,1],(expm(A*t[i])@kick[:4])[1],direct[1],feedback[1],error]


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows,curves,checks = [],[],[]
    for h in [.02,.01,.005]:
        for wall in [12,18]:
            x = h*np.arange(1,round(wall/h))
            for free in [True,False]:
                lam,U = eigh_tridiagonal(2/h**2+potential(sol,x,free),
                                          np.full(len(x)-1,-1/h**2))
                w = np.sqrt(lam)
                for width in [.2,.15]:
                    probes = np.maximum(1-((x[:,None]-[.4,1.,1.6])/width)**2,0)**5
                    probes /= np.linalg.norm(probes,axis=0)
                    np.testing.assert_allclose(probes.T@probes,np.eye(3),atol=1e-14)
                    F = U.T@probes
                    X = F.T@(F/(2*w[:,None]))
                    Y = F.T@(F*(w[:,None]/2))
                    ix = np.ix_([0,2],[0,2])
                    small,e2 = clock(X[ix],Y[ix])
                    full,e3 = clock(X,Y)
                    keep = [0,2,3,5]
                    reduced = full[np.ix_(keep,keep)]
                    # Compare both canonical blocks after scaling momenta to
                    # the same units as positions with a common reference.
                    scale = np.sqrt(X[0,0]/Y[0,0])
                    d = np.array([1,1,scale,scale])
                    def units(G):
                        return G*d[:,None]/d[None,:]
                    a,b = units(small),units(reduced)
                    factor = np.sum(a*b)/np.sum(b*b)
                    residual = np.linalg.norm(a-factor*b)/np.linalg.norm(a)
                    def physical(t):
                        return np.sum(F[:,2]*F[:,0]*np.sin(w*t)/w)
                    def response(G,t):
                        n = len(G)//2
                        return expm(G*t)[n-1,n]
                    group = [0,2,3,5]
                    step = expm(full*.2)[np.ix_(group,group)]
                    closure = np.linalg.norm(units(step@step-expm(full*.4)[np.ix_(group,group)]))
                    rows.append([h,wall,int(free),width,small[1,2],full[2,3],
                                 full[1,3],factor,residual,closure,response(small,.4),
                                 response(full,.4),physical(.4),physical(1.2),*e2,*e3])
                    if h==.005 and wall==18 and width==.2:
                        checks.extend([[int(free),*row] for row in memory(full)])
                        print(*rows[-1],flush=True)
                        for t in np.linspace(0,2,401):
                            curves.append([int(free),t,response(small,t),response(full,t),
                                           physical(t)])
    base.save(out,'modular','step wall free width pair_velocity triple_velocity middle_velocity factor residual closure pair04 triple04 physical04 physical12 pair1 pair2 triple1 triple2 triple3',rows)
    base.save(out,'curves','free parameter pair triple physical',curves)
    base.save(out,'memory','free parameter shared truncated direct_velocity memory_velocity max_error',checks)


if __name__=='__main__':
    run(Path(sys.argv[1]))
