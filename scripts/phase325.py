"""Information metrics and constrained radial energies in Phase 324 units."""
from pathlib import Path
from itertools import permutations
import numpy as np
from scipy.integrate import solve_bvp, simpson, quad
from scipy.linalg import block_diag, expm, eigh_tridiagonal
from scipy.optimize import brentq
from phase161 import save, trial, charge, qp
from phase307 import gamma, generator
from phase322 import geometry, backgrounds
from phase235_core import L

pi = np.pi
out = Path(__file__).resolve().parents[1]/'data'/'phase325'


def metric(rho, directions):
    d,V = np.linalg.eigh(rho)
    assert min(d)>0
    diff = d[:,None]-d
    divided = np.divide(np.log(d[:,None])-np.log(d),diff,
                        out=2/(d[:,None]+d),where=abs(diff)>1.e-10)
    Z = V.conj().T@directions@V
    return np.array([np.einsum('iab,jab,ab->ij',Z.conj(),Z,w).real
                     for w in (divided,2/(d[:,None]+d))])


def states():
    rng = np.random.default_rng(325)
    rows = []
    signs = []
    chirality = np.linalg.multi_dot(list(gamma))
    grade = block_diag(chirality,chirality)
    for p in (.5,1.):
        for q in (.05,.5,.95):
            C = p*q*np.arctanh(q)
            def op(u,tangent=False):
                X = np.einsum('i,ijk->jk',u,gamma)
                return block_diag(X,X if p==1 else (0*X if tangent else gamma[0]))
            def state(u):
                return (np.eye(8)+q*op(u))/8
            K0 = generator(state([1,0,0,0]))
            errors = []
            for _ in range(24):
                u,*basis = np.linalg.qr(rng.normal(size=(4,4)))[0].T
                rho = state(u)
                K = generator(rho)
                D = np.array([q*op(e,True)/8 for e in basis])
                if _==0:
                    for flip in (1,-1):
                        T = D.copy()
                        T[0] *= flip
                        triple = sum(np.linalg.det(np.eye(3)[list(perm)])*
                                     np.linalg.multi_dot(T[list(perm)]) for perm in permutations(range(3)))/6
                        det = flip*np.linalg.det(np.vstack([u,*basis]))
                        ungraded = np.trace(rho@triple)
                        graded = np.trace(grade@rho@triple)
                        expected = 8*p*(q/8)**4*det
                        assert abs(ungraded)<1e-14 and abs(graded/expected-1)<1e-10
                        signs.append([p,q,det,abs(ungraded),graded.real,expected])
                target = np.array([C,p*q*q])[:,None,None]*np.eye(3)
                U = expm(1j*K*rng.uniform(-10,10))
                rel = np.trace(rho@(K0-K)).real
                errors.append([abs(metric(rho,D)-target).max(),
                               abs(metric(rho,U@D@U.conj().T)-target).max(),
                               abs(rel/C-(1-u[0])),abs(U@rho@U.conj().T-rho).max()])
            err = np.max(errors,axis=0)
            assert max(err)<1e-10
            rows.append([p,q,C,p*q*q,2*pi*pi*C**1.5,*err])
    save(out,'metric','p q BKM SLD raw_BKM_volume metric_error flow_error vacuum_error stationary_error',rows)
    save(out,'orientation','p q determinant ungraded_abs graded predicted',signs)


def modes():
    lam,O = np.linalg.eigh(L)
    C = .5*np.arctanh(.5)
    rows = []
    for name,c in [('equal',np.full(12,C)),('unequal',np.linspace(.25,1.,12)*C)]:
        M = O.T@np.diag(c)@O
        np.testing.assert_allclose(np.linalg.eigvalsh(M),np.sort(c))
        assert np.isclose(12*M[0,0],sum(c))
        source = O.T@np.ones(12)/12
        assert np.linalg.norm(source[1:])<1e-12
        for i in range(12):
            rows.append([name,i,lam[i],M[i,i],np.linalg.norm(np.delete(M[i],i)),source[i]])
    save(out,'modes','blocks index graph_eigenvalue metric_diagonal mixing_norm mean_projection',rows)
    rows = []
    for label,j in backgrounds.items():
        for r in (.1,1.,10.):
            f,N,w = geometry(r,j)
            for m in (-1,0,1):
                gap = 2*np.arctanh(.5)
                omega = N*gap+m*w
                assert np.isclose((omega-m*w)/N,gap)
                rows.append([label,r,m,N,w,omega])
    save(out,'clocks','metric radius azimuth lapse drag coordinate_frequency',rows)


def radial(j,a,lo,hi,tol):
    # y=log r, P=N sqrt(f) dF/dy. Magnetic and mechanical momenta vanish.
    def factors(y):
        f,N,_ = geometry(np.exp(y),j)
        return N*np.sqrt(f),N/np.sqrt(f)
    def Q(F):
        return charge(F)-2*a*np.sin(F)**3/(3*pi)
    def dQ(F):
        return qp(F)*(1+a*np.cos(F))
    def ode(y,Z):
        F,P = Z
        A,B = factors(y)
        return np.array([P/A,B*(np.sin(2*F)+np.exp(-2*y)*Q(F)*dQ(F))-P])
    ends = np.log([lo,hi])
    Al,Ar = factors(ends)[0]
    def bc(l,r):
        return [l[1]/Al-l[0]+pi,r[1]/Ar+2*r[0]]
    y = np.linspace(*ends,601)
    initial = trial(np.exp(y)/.32)
    initial[1] *= factors(y)[0]
    sol = solve_bvp(ode,bc,y,initial,tol=tol,max_nodes=50000)
    if not sol.success:
        raise RuntimeError(sol.message)
    y = np.linspace(*ends,16001)
    r = np.exp(y)
    F,P = sol.sol(y)
    A,B = factors(y)
    V = P/A
    assert min(F)>0 and max(F)<pi and max(V)<0
    gradient = simpson(r*(A*V**2+2*B*np.sin(F)**2),x=y)+Al*lo*V[0]**2+2*Ar*hi*F[-1]**2
    tail = quad(lambda t:geometry(1/t,j)[1]/np.sqrt(geometry(1/t,j)[0]),0,1/hi)[0]
    electric = simpson(B*Q(F)**2/r,x=y)+tail
    half = np.exp(brentq(lambda z:Q(sol.sol(z)[0])-.5,*ends))
    # Dirichlet radial second variation on interior log-radius nodes.
    z,h = np.linspace(*ends,3001,retstep=True)
    mid = (z[:-1]+z[1:])/2
    kinetic = np.exp(mid)*factors(mid)[0]/h**2
    z = z[1:-1]
    t = sol.sol(z)[0]
    dd = -2*np.sin(2*t)*(1+a*np.cos(t))/pi-a*qp(t)*np.sin(t)
    potential = factors(z)[1]*(2*np.exp(z)*np.cos(2*t)+np.exp(-z)*(dQ(t)**2+Q(t)*dd))
    diag = (kinetic[1:]+kinetic[:-1]+potential)*np.exp(-z)
    off = -kinetic[1:-1]*np.exp(-(z[1:]+z[:-1])/2)
    eig = eigh_tridiagonal(diag,off,select='i',select_range=(0,0),eigvals_only=True)[0]
    assert eig>0
    if j is None:
        assert abs(gradient-electric)<1.e-5
    return [(gradient+electric)/(8*pi),half,gradient/(8*pi),electric/(8*pi),eig,max(sol.rms_residuals)]


def energies():
    rows = []
    old = np.genfromtxt(out.parent/'phase161/radial.csv',delimiter=',',names=True)[-1]['I']
    for a in (0.,1.,-1.):
        density = lambda t:2/pi*np.sin(t)**2*(1+a*np.cos(t))
        assert np.isclose(quad(density,0,pi)[0],1)
        flat_floor = quad(lambda t:t*density(t),0,pi)[0]/(4*pi)
        for label,j in backgrounds.items():
            pair = []
            for lo,hi,tol in [(1e-4,60,1e-6),(5e-5,120,1e-8)]:
                result = radial(j,a,lo,hi,tol)
                rows.append([label,a,lo,hi,flat_floor,*result])
                pair.append(result)
            np.testing.assert_allclose(pair[0][:2],pair[1][:2],rtol=2e-5)
            if j is None:
                assert result[0]>flat_floor
                if a==0:
                    np.testing.assert_allclose(result[0]*8*pi,old,rtol=1.e-6)
    save(out,'radial','metric tilt inner outer flat_bound energy half_flux_radius sigma electric eigen residual',rows)
    E = rows[1][5]
    save(out,'couplings','g Z canonical_charge alpha flat_energy',
         [[g,Z,g/np.sqrt(Z),g*g/(4*pi*Z),E*abs(g)/np.sqrt(Z)]
          for g,Z in [(0,1),(.5,1),(1,1),(1,4),(2,1)]])


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    states()
    modes()
    energies()
