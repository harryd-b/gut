"""One mean-current theory, fixed massive poles, variable common stiffness."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from scipy.optimize import brentq
from scipy.linalg import cholesky_banded
from sympy import Matrix
from phase332 import patterns
from phase333 import save, charge, qp
from phase282gravity import solve,step

out = Path(__file__).resolve().parents[1]/'data'/'phase344'
out.mkdir(exist_ok=True)
S = patterns().astype(int)
G = Matrix(S[:,1:].tolist())
print('Gram spectrum', (G.T*G/12).eigenvals())
assert sorted((float(x),m) for x,m in (G.T*G/12).eigenvals().items())==[(0.,4),(4/3,3),(2.,3)]


def charged(k,b,seed):
    # Fixed physical boundaries, independent of the scale b.
    lo,hi = 5e-5,100.
    y = np.linspace(np.log(lo),np.log(hi),801)
    def ode(y,z):
        F,u,C,a = z
        N = 1-C
        q = charge(F)
        E = b*b*np.exp(-2*y)
        U = 2*np.sin(F)**2+E*q*q
        return np.array([u,(np.sin(2*F)+E*q*qp(F))/N-(1+(C-k*U)/N)*u,
                         k*(N*u*u+U)-C,k*u*u])
    def bc(l,r):
        return [l[1]-l[0]+np.pi, r[1]+2*r[0],l[2]-k*l[1]**2,r[3]]
    sol = solve_bvp(ode,bc,y,seed(y-np.log(b)),tol=2e-8,max_nodes=30000)
    assert sol.success
    F,u,C,a = sol.sol(y)
    assert max(C)<1 and abs(charge(F[-1])-charge(F[0])-1)<1e-7
    half = np.exp(brentq(lambda z:sol.sol(z)[0]-np.pi/2,*y[[0,-1]]))
    mass = (hi*C[-1]/k+b*b/hi+2*hi*F[-1]**2)/(8*np.pi)
    return sol,[k,b,b*b,np.exp(a[0])*np.sqrt(1-C[0]),half,mass,half/b,mass/b,
                charge(F[-1])-charge(F[0]),b*b*charge(F[-1]),max(sol.rms_residuals)]


def mean_curvature(F,b,g):
    return -2*b*b*charge(F)*np.sin(2*F)/np.pi*(1 if g<0 else g)


def margin(sol,k,b,g,R,n,drop=False):
    # g<0 means common. Otherwise eigenvalue of balanced Gram.
    y,dy = np.linspace(np.log(.005),np.log(R),n+1,retstep=True)
    mid = (y[:-1]+y[1:])/2
    r = np.exp(mid)
    F,u,C,a = sol.sol(mid)
    N = 1-C
    dim = 1 if g<=0 or drop else 2
    eye = np.eye(2*dim)
    B,D = (eye[:dim]+eye[dim:])/2,(eye[dim:]-eye[:dim])/dy
    if dim==2:
        D[1] += 2*B[1]
    ref = N[:,None,None]*(D.T@D)+2*np.outer(B[0],B[0])
    if dim==2:
        ref += (r*r)[:,None,None]*np.outer(B[1],B[1])
    w = mean_curvature(F,b,g)/r**2
    H = ref.copy()
    if g<0:
        w += 2*np.cos(2*F)-2+b*b*qp(F)**2/r**2
        H -= (2*k*N*u*u)[:,None,None]*(np.outer(B[0],D[0])+np.outer(D[0],B[0]))
    elif dim==2:
        Y = np.outer(np.sqrt(g)*qp(F)/r,B[0])+np.outer(r,B[1])
        H += Y[:,:,None]*Y[:,None,:]-(r*r)[:,None,None]*np.outer(B[1],B[1])
    H += w[:,None,None]*np.outer(B[0],B[0])
    def band(M):
        M = M*(r*np.exp(a)*dy)[:,None,None]
        T = np.zeros((2*dim,dim*(n+1)))
        for i in range(2*dim):
            for j in range(i+1):
                T[i-j,j:j+n*dim:dim] += M[:,i,j]
        T = T[:,dim:-dim].copy()
        for i in range(1,2*dim):
            T[i,-i:] = 0
        return T
    H0,H1 = band(H),band(ref)
    cholesky_banded(H1,lower=True)
    def positive(t):
        try:
            cholesky_banded(H0-t*H1,lower=True)
            return True
        except np.linalg.LinAlgError:
            return False
    l,h = -100.,2.
    assert positive(l) and not positive(h)
    for _ in range(40):
        m = (l+h)/2
        if positive(m):
            l = m
        else:
            h = m
    return l


def controls():
    t = np.linspace(.01,.7,50)
    signs = np.sign(S.T@S[:,1])
    assert np.array_equal(S@signs,4*S[:,1])
    other = np.zeros(11)
    other[[4,6,10]] = [1,-1,-1]
    Q = (charge(np.outer(S@other,t))-1).mean(0)
    np.testing.assert_allclose(Q,-np.sin(2*t)**3/(2*np.pi),atol=1e-14)
    T = np.outer(S[:,1],np.pi-4*t)
    assert np.max(abs((charge(T)-1).mean(0)))<1e-14
    rows = []
    for b in (.8,1.,1.25):
        Z = b**-2
        # thermal oscillator frequency one, modular gap one
        nu = .5/np.tanh(.5)
        K = np.eye(12)+(Z-1)*np.ones((12,12))/12
        np.testing.assert_allclose(K@S[:,1:],S[:,1:],atol=1e-14)
        assert np.min(np.linalg.eigvalsh(K))>0
        assert np.isclose(np.linalg.solve(K,np.ones(12)).mean(),b*b)
        rows.append([b,Z,b*b,Z**-1*Q[-1],nu/Z,nu*Z,nu])
    save(out,'controls','b Z residue neutral_field_factor var_A var_P symplectic',rows)


def curvature():
    # Independent finite differences before diagonalising the site action.
    rng = np.random.default_rng(344)
    rows = []
    for b in (.8,1.,1.25):
        for F in (.7,1.9):
            u = rng.normal(size=10)
            u /= np.linalg.norm(u)
            v = S[:,1:]@u
            h = rng.normal(size=12)
            h -= h.mean()
            def energy(t):
                q = charge(F+t*v)
                return b*b*q.mean()**2+np.mean((q-q.mean()+t*h)**2)
            exact = (mean_curvature(F,b,u@(S[:,1:].T@S[:,1:]/12)@u)
                     +np.mean((qp(F)*v+h)**2))
            e = .0002
            fd = (energy(e)+energy(-e)-2*energy(0))/(2*e*e)
            assert abs(fd-exact)<1e-6
            rows.append([b,F,fd,exact,abs(fd-exact)])
    save(out,'curvature','b F finite analytic error',rows)


def run():
    controls()
    curvature()
    bases,tests = [],[]
    s = solve(1.,2e-5,150.,1e-7)
    for k in (.05,.10):
        s = step(1.,k,2e-5,150.,1e-7,s)
        for b in (.8,1.,1.25):
            sol,row = charged(k,b,lambda y:s.sol(y)[[0,1,4,5]])
            bases.append(row)
            for R,n in [(40,300),(40,600),(80,646)]:
                m = [margin(sol,k,b,g,R,n) for g in (-1,0,4/3,2)]
                floor = margin(sol,k,b,2,R,n,True)
                assert min(m[1:])>=min(1.,floor)-1e-8
                tests.append([k,b,R,n,*m,floor])
            print(*[round(x,7) for x in row[:6]+m])
    save(out,'charged','k b residue center half mass scaled_half scaled_mass degree flux residual',bases)
    save(out,'stability','k b outer cells common null gram4over3 gram2 lower_form',tests)


if __name__=='__main__':
    run()
