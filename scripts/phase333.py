"""Hidden product windings and full radial response around a neutral texture."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp,simpson,solve_ivp
from scipy.linalg import eig_banded
from scipy.optimize import brentq
from phase332 import patterns
from phase161 import save,charge,qp
from phase282gravity import solve,step,record

pi = np.pi
out = Path(__file__).resolve().parents[1]/'data'/'phase333'
out.mkdir(exist_ok=True,parents=True)
S = patterns()
gram = S.T@S/12


def neutral(lo,hi,tol):
    # F on factor 1, sign-adjusted H on the other nine neutral factors.
    signs = np.sign(gram[:,1])
    assert np.array_equal(S@signs,4*S[:,1])
    y = np.linspace(np.log(lo),np.log(hi),601)
    F,u,V,h = solve(0.,lo,hi,tol).sol(y)
    z = np.zeros_like(y)
    guess = np.array([F,u,z,z,V,h,z,z])
    for coupling,k in [(.2,0),(.4,0),(.6,0),(.8,0),(1.,0),(1.,.05),(1.,.1)]:
        def ode(y,Y):
            F,u,H,v,V,h,C,a = Y
            r = np.exp(y)
            N,B = 1-C,np.exp(a)
            T = F+3*coupling*H
            flux = charge(T)+h
            src = qp(T)*flux/r**2
            U = 2*np.sin(F)**2+18*np.sin(H)**2+flux**2/r**2
            P = (r*V/B)**2/N
            grad = u**2+9*v**2
            drag = 1+(C-k*U)/N
            return np.array([u,(np.sin(2*F)+src)/N-drag*u,
                             v,(np.sin(2*H)+coupling*src/3)/N-drag*v,
                             -B*flux/r,-r**3*V/(B*N),k*(N*grad+U+P)-C,k*(grad+P/N)])
        def bc(l,b):
            core = l[1]**2+9*l[3]**2+(lo*l[4]*np.exp(-l[7]))**2/3
            return [l[0]-l[1]-pi,b[1]+2*b[0],l[2]-l[3],b[3]+2*b[2],
                    l[5]+lo**3*l[4]*np.exp(-l[7])/3,charge(b[0]+3*coupling*b[2])+b[5]-hi*(1+hi)*b[4],
                    l[6]-k*core,b[7]]
        sol = solve_bvp(ode,bc,y,guess,tol=tol,max_nodes=25000)
        if not sol.success:
            raise RuntimeError((coupling,k,sol.message))
        guess = sol.sol(y)
        if coupling==1:
            yield k,sol


def measure(k,sol,lo,hi):
    y = np.linspace(np.log(lo),np.log(hi),12001)
    r = np.exp(y)
    F,u,H,v,V,h,C,a = sol.sol(y)
    N,B = 1-C,np.exp(a)
    T = F+3*H
    flux = charge(T)+h
    sigma = N*(u*u+9*v*v)+2*np.sin(F)**2+18*np.sin(H)**2
    tail = 2*hi*(F[-1]**2+9*H[-1]**2)
    I = simpson(r*(sigma+flux**2/r**2+(r*V/B)**2/N),x=y)+tail
    if k:
        I += lo*C[0]/k
        assert abs(hi*C[-1]/k+tail-I)<1.e-6
    half = np.exp(brentq(lambda t:sol.sol(t)[0]+3*sol.sol(t)[2]-pi/2,y[0],y[-1]))
    assert min(N)>0 and abs(charge(T[-1])-charge(T[0])-1)<1.e-5
    return [hi,k,I/(8*pi),half,B[0]*np.sqrt(N[0]),min(N),max(abs(H)),max(sol.rms_residuals)]

def radial(sol,k,hi,n,charged):
    grid,dy = np.linspace(np.log(.0005),np.log(hi),n+1,retstep=True)
    y = (grid[1:]+grid[:-1])/2
    r = np.exp(y)
    if charged:
        F,u,V,h,C,a = sol.sol(y)
        H,v = F*0,u*0
        T = F
        flux = charge(F)
    else:
        F,u,H,v,V,h,C,a = sol.sol(y)
        T = F+3*H
        flux = charge(T)+h
    N,B = 1-C,np.exp(a)
    w = (qp(T)**2-2*np.sin(2*T)*flux/pi)/r**2
    def low(angles,direction,screen,live,direct=False):
        b = len(angles)+int(screen)
        eye = np.eye(2*b)
        mid = (eye[:b]+eye[b:])/2
        der = (eye[b:]-eye[:b])/dy
        M = np.zeros((n,2*b,2*b))
        for i,angle in enumerate(angles):
            M += N[:,None,None]*np.outer(der[i],der[i])
            M += (2*np.cos(2*angle))[:,None,None]*np.outer(mid[i],mid[i])
        d = np.array(direction)@mid[:len(angles)]
        weight = qp(T)**2/r**2 if direct else w
        M += weight[:,None,None]*np.outer(d,d)
        if screen:
            z = mid[-1]
            dz = der[-1]+2*z
            M += N[:,None,None]*np.outer(dz,dz)+r[:,None,None]**2*np.outer(z,z)
            M += qp(T)[:,None,None]*(np.outer(z,d)+np.outer(d,z))
        if live:
            X = u[:,None]*mid[0]
            P = u[:,None]*der[0]
            if not charged:
                t = -r*V/(B*N)
                X += 3*v[:,None]*mid[1]+t[:,None]*z
                P += 3*v[:,None]*der[1]+t[:,None]*dz
            M -= (2*k*N)[:,None,None]*(X[:,:,None]*P[:,None,:]+P[:,:,None]*X[:,None,:])
        M *= (r*B*dy)[:,None,None]
        norm = np.repeat(np.sqrt(np.exp(grid+sol.sol(grid)[-1])*dy),b)
        band = np.zeros((2*b,len(norm)))
        for i in range(2*b):
            for j in range(i+1):
                band[i-j,j:j+b*n:b] += M[:,i,j]/(norm[i:i+b*n:b]*norm[j:j+b*n:b])
        ab = band[:,b:-b].copy()
        for i in range(1,2*b): ab[i,-i:] = 0
        return eig_banded(ab,lower=True,select='i',select_range=(0,0),eigvals_only=True)[0]
    shared = low([F],[1],False,True) if charged else low([F,H],[1,1],True,True)
    common = shared if charged else low([F*0],[1],False,False)
    transverse = [low([H],[np.sqrt(lam)],lam>0,False) for lam in (0.,4/3,2.)]
    direct = ([low([H],[np.sqrt(lam)],True,False,True) for lam in (4/3,2.)]
              if charged else transverse[1:])
    direct_common = shared if charged else low([F*0],[0],False,False)
    return [shared,common,*transverse,direct_common,*direct]


def cores():
    masses,tests = [],[]
    for lo,hi,n,tol in [(1e-4,40,600,1.e-6),(5.e-5,80,1200,5.e-8)]:
        charged = solve(1.,lo,hi,tol)
        bare = solve(0.,lo,hi,tol)
        for k,sol in neutral(lo,hi,tol):
            bare = step(0.,k,lo,hi,tol,bare)
            charged = step(1.,k,lo,hi,tol,charged)
            row = measure(k,sol,lo,hi)
            y = np.linspace(np.log(lo),np.log(hi),5001)
            F,u,V,h,C,a = bare.sol(y)
            force = qp(F)*(charge(F)+h)*np.exp(-2*y)/3
            if k:
                original = record(0.,k,lo,hi,bare)['massRatio']
            else:
                from phase282core import assess
                original = assess(solve(0.,lo,hi,tol),0.,lo,hi)[0]['massRatio']
            masses.append([*row,original,max(abs(force))])
            for name,profile in [('charged',charged),('relaxed',sol)]:
                tests.append([hi,k,name,*radial(profile,k,hi,n,name=='charged')])
    save(out,'cores','outer gravity mass half_flux center minN peak_H residual bare_mass normal_force',masses)
    save(out,'radial','outer gravity core shared common kernel four_thirds two direct_common direct_four_thirds direct_two',tests)
    a,b = np.split(np.array(masses),2)
    np.testing.assert_allclose(a[:,2:7],b[:,2:7],rtol=1.e-4)
    a,b = np.split(np.array([r[3:] for r in tests]),2)
    assert min(a.min(),b.min())>0
    np.testing.assert_allclose(a[:,0],b[:,0],rtol=.001)
    np.testing.assert_allclose(a,b,rtol=.03)

def hidden():
    from sympy import Matrix
    basis = np.array([list(x) for x in Matrix(S).nullspace()],int)
    assert np.array_equal(basis[:,7:],np.eye(4)) and not (S@basis.T).any()
    assert not basis[:,0].any()
    save(out,'basis',' '.join('n'+str(j) for j in range(11)),basis)
    np.testing.assert_allclose(np.linalg.eigvalsh(gram),[0]*4+[1]+[4/3]*3+[2]*3,atol=1e-12)
    np.testing.assert_allclose(np.linalg.eigvalsh(gram[2:,2:]),[0]*3+[1]+[4/3]*3+[2]*2,atol=1e-12)
    e = np.eye(11)[1]
    c = np.sign(gram[:,1])
    np.testing.assert_allclose(np.linalg.pinv(S)@S[:,1],e/2+(c-e)/6,atol=1e-12)
    n = basis[0]
    def terms(y):
        x = np.exp(y)
        F = pi*(1-1.5*x+.5*x**3)
        return (n@n)*(1.5*pi*x*(1-x*x))**2,2*sum(np.sin(j*F)**2 for j in n)
    rows = []
    y = np.linspace(-16,0,8001)
    g,w = terms(y)
    for k in (0,.01,.025,.05):
        def rhs(y,state):
            grad,ang = terms(y)
            return [k*((1-state[0])*grad+ang)-state[0],k*grad]
        sol = solve_ivp(rhs,(-16,0),[k*g[0],0],t_eval=y,rtol=1e-10,atol=1e-12)
        C,a = sol.y
        assert sol.success and max(C)<1
        mass = simpson(np.exp(y)*((1-C)*g+w),x=y)/(8*pi)
        np.testing.assert_allclose(C[-1],8*pi*k*mass,atol=1e-9)
        np.testing.assert_allclose(a[-1],k*(n@n)*3*pi*pi/8,atol=1e-9)
        for R in (.25,1,4):
            rows.append([k,R,R*mass,max(C),C[-1],np.exp(-a[-1]),np.sqrt(1-C[-1])])
    save(out,'hidden','gravity R mass peak_C surface_C polar_center polar_surface',rows)

    x = np.linspace(0,1,4001)
    b = S[:,[4,6,10]]@[1,-1,-1]
    assert sorted(b)==[-1]*9+[3]*3
    assert np.array_equal(b,b[[3,7,11,4,0,8,1,6,9,5,2,10]])
    scan = []
    for peak in np.linspace(0,pi/4,17):
        t = peak*x*(1-x*x)**2*np.sqrt(5)*25/16
        Q = charge(np.outer(b,t)).mean(axis=0)-1
        np.testing.assert_allclose(Q,-np.sin(2*t)**3/(2*pi),atol=1e-14)
        assert Q[0]==Q[-1]==0
        energy = simpson((Q/np.where(x==0,1,x))**2,x=x)/(8*pi)
        scan.append([peak,min(Q),energy])
    save(out,'flux','amplitude min_enclosed flat_photon_energy',scan)


if __name__=='__main__':
    hidden()
    cores()
