"""Phase 195. Dimensionless pulsating rotor in the Phase 161 field family."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson, solve_bvp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import minimize_scalar
import phase161 as model
from phase161_moment import compute

alpha = 1/137.035999206
root = Path(__file__).resolve().parents[1]/'data'


def profile(left,right,tol):
    _,I,r2,K,D,D2,g0,g,MR = compute(left,right,tol)
    z = np.linspace(np.log(left),np.log(right),501)
    sol = solve_bvp(model.rhs,model.boundary,z,model.trial(np.exp(z)/.45),
                    tol=tol,max_nodes=50000)
    assert sol.success
    y = np.linspace(z[0],z[-1],40001)
    x = np.exp(y)
    F,V = sol.sol(y)
    I2,IC = model.energies(y,(F,V))
    # F ~ c/x^2 and dF/dlog(x) ~ -2c/x^2.
    H = simpson(x**3*V**2,x=y)+4*right**3*F[-1]**2
    assert abs(I2+IC-I)<1e-8 and abs(D-D2)<1e-7
    return np.array([I2,IC,r2,K,D,H,g])


def params(P,s,j,em):
    I2,IC,r2,K,D,H,g = P
    L = 2*alpha/3*(K*s**3+em*D*s/3)
    V = alpha/2*(I2*s+em*IC/s)
    return L,V,j*(j+1)/(2*L)


def classical(P):
    rows = []
    for j in (0.,.5):
        def energy(s):
            _,V,rot = params(P,s,j,1)
            return V+rot
        opt = minimize_scalar(energy,bounds=(.01,100),method='bounded',
                              options={'xatol':1e-10})
        assert opt.success
        for s in (1.,opt.x):
            L,V,rot = params(P,s,j,1)
            r = s*np.sqrt(P[2])
            rows.append([j,s,L,V,rot,V+rot,(V+rot)*r,2*(V+rot)*r*r/(3*L),
                         np.sqrt(j*(j+1))*r/L])
    assert abs(rows[0][7]-P[6])<1e-8
    return rows


def spectrum(P,j,em,n,edge,measure=1,curves=None):
    # In u=s^(3/2), the radial metric coefficient is constant.
    I2,IC,r2,K,D,H,g = P
    mass = 4*alpha*H/9
    du = edge**1.5/n
    u = (np.arange(n)+.5)*du
    s = u**(2/3)
    sf = (np.arange(n+1)*du)**(2/3)
    L,V,rot = params(P,s,j,em)
    w = L**(1.5*measure)
    face = (2*alpha/3*(K*sf**3+em*D*sf/3))**(1.5*measure)
    face[0] = 0.  # regular zero flux
    face[-1] *= 2  # half-cell to Dirichlet wall
    scale = 1/(2*mass*du**2)
    diag = scale*(face[:-1]+face[1:])/w+V+rot
    off = -scale*face[1:-1]/np.sqrt(w[1:]*w[:-1])
    eig,U = eigh_tridiagonal(diag,off,select='i',select_range=(0,1),
                             lapack_driver='stebz',tol=1e-13)
    results = []
    # u times logarithmic derivative of volume weight
    slope = (3*K*s*s+em*D/3)/(K*s*s+em*D/3)
    logw = measure*slope
    dpot = alpha/3*(I2*s-em*IC/s)-rot*(2/3)*slope
    slope_f = (3*K*sf[1:]**2+em*D/3)/(K*sf[1:]**2+em*D/3)
    for level,E in enumerate(eig):
        v = U[:,level]
        prob = v*v
        psi = v/np.sqrt(w)
        avg = lambda f: prob@f
        # Radial kinetic energy on links including the final wall.
        link = scale*face[1:]*np.diff(np.r_[psi,0.])**2
        kinetic = link.sum()
        Hpsi = diag*v
        Hpsi[1:] += off*v[:-1]
        Hpsi[:-1] += off*v[1:]
        error = np.linalg.norm(Hpsi-E*v)/E
        assert abs(kinetic+avg(V+rot)-E)<1e-8
        virial = (link@(measure*slope_f-2)+avg(dpot+(V+rot-E)*logw))/E
        r = np.sqrt(r2*avg(s*s))
        gyro = 2*E*r2*avg(s*s/L)/3 if em and j else np.nan
        angular = np.sqrt(j*(j+1)*r2*avg((s/L)**2))
        radial = np.sqrt(link@(2*r2/(alpha*H*sf[1:])))
        # Check the ground-state quantum potential where probability is appreciable.
        mask = prob>1e-6*prob.max()
        qp = (Hpsi[mask]/v[mask]-V[mask]-rot[mask])
        balance = np.max(abs(qp+V[mask]+rot[mask]-E))/E
        results.append([em,measure,j,n,edge,level,E,avg(s),r,E*r,gyro,
                        avg(V),avg(rot),kinetic,angular,radial,error,virial,balance])
        if curves is not None and level==0:
            curves.extend([em,j,a,b,c,d,e] for a,b,c,d,e in
                          zip(s,prob*1.5*np.sqrt(s)/du,V,rot,E-V-rot))
    return results


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    profiles = [profile(1e-4,40,1e-6),profile(5e-5,80,1e-8)]
    assert np.max(abs(profiles[0]/profiles[1]-1))<.001
    model.save(out,'profile','I2 IC r2 K D H classical_g',profiles)
    P = profiles[1]
    model.save(out,'classical','j size inertia static spin energy MR g_response angular',classical(P))
    rows,curves = [],[]
    for em,j,measure in [(1,.5,1),(1,0.,1),(0,.5,1),(0,0.,1),(1,.5,0)]:
        group = []
        for n,edge in ((3000,70),(6000,70),(12000,70),(24000,70),(36000,92)):
            sol = spectrum(P,j,em,n,edge,measure,curves if n==6000 and measure else None)
            group.append(np.array(sol))
            rows.extend(sol)
        for previous in group[-3:-1]:
            delta = abs(previous[:,[6,8,10]]/group[-1][:,[6,8,10]]-1)
            assert np.nanmax(delta)<.001,delta
        print(em,j,measure,group[-1][0],group[-1][1,6]/group[-1][0,6])
    model.save(out,'states','em measure j cells edge level energy mean_s rms_radius MR g static rotation kinetic angular radial residual virial balance',rows)
    model.save(out,'density','em j s density static rotation quantum_potential',curves)


if __name__=='__main__':
    run(Path(sys.argv[1]))
