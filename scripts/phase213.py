"""Solve in a common physical radius coordinate, retaining the ADM mass variable."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from scipy.optimize import brentq
import phase169 as ref
from phase161 import charge, qp, trial, save

pi = np.pi
f = 1.


def solve(g,k,fine,previous):
    G = k/(4*pi*f*f)
    y = np.linspace(-14 if fine else -12,7 if fine else 5,1001 if fine else 601)
    r = np.exp(y)
    if previous is None:
        # Same trial radius for all charge magnitudes.
        guess = np.vstack((trial(r/.035),np.zeros((2,len(r)))))
    else:
        guess = previous.sol(y)

    def ode(y,Z):
        r = np.exp(y)
        F,V,m,a = Z
        N = 1-2*G*m/r
        E = g*charge(F)/(4*pi*r*r)
        density = .5*(f*f*(N*V*V+2*np.sin(F)**2)/(r*r)+E*E)
        my = 4*pi*r**3*density
        ay = 4*pi*G*f*f*V*V
        Ny = 2*G*(m-my)/r
        force = np.sin(2*F)+g*E*qp(F)/(4*pi*f*f)
        return np.array([V,force/N-(1+ay+Ny/N)*V,my,ay])

    def bc(left,right):
        F,V,m,a = left
        return [V-F+pi,m-2*pi*f*f*r[0]*V**2,right[1]+2*right[0],right[3]]

    sol = solve_bvp(ode,bc,y,guess,tol=1e-9 if fine else 1e-7,max_nodes=45000)
    if not sol.success or np.min(1-2*G*sol.y[2]/np.exp(sol.x))<=0 or np.max(sol.y[1])>=0:
        raise RuntimeError((g,k,sol.message))
    return sol


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,checks = [],[]
    reference = {}
    prev = None
    for k in (0.,.1,.2):
        prev = ref.static(k,prev,True)
        reference[k] = (prev,ref.measure(prev,k))
    for fine in (False,True):
        for g in (.5,1.,2.):
            last = None
            ell = g/(4*pi*f)
            for k,(profile,control) in reference.items():
                sol = solve(g,k,fine,last)
                last = sol
                G = k/(4*pi*f*f)
                start,end = sol.x[[0,-1]]
                half = np.exp(brentq(lambda y: sol.sol(y)[0]-pi/2,start,end))
                F,V,m,a = sol.sol(end)
                R = np.exp(end)
                mass = m+g*g/(8*pi*R)+4*pi*f*f*R*F**2
                y = np.linspace(-7,6,4001)
                r = ell*np.exp(y)
                F,V,m,a = sol.sol(np.log(r))
                C = 2*G*m/r
                E = g*charge(F)/(4*pi*r*r)
                err = np.max(abs(np.array([F,V,C,a])-profile.sol(y)),axis=1)
                flux = 4*pi*r[-1]**2*E[-1]
                radius_err = abs(half/(ell*control[6])-1)
                mass_err = abs(mass/(g*f*control[1])-1)
                # With the original metric and size frozen, double g in
                # the source term only. Measure the residual of the F equation.
                residual = np.max(abs(3*g*E*qp(F)/(4*pi*f*f)))
                alpha = g*g/(4*pi)
                lapse = np.exp(sol.sol(start)[3])
                rows.append([int(fine),g,k,alpha,half,mass,mass*ell,mass*ell/alpha,
                             C.max(),lapse,flux])
                checks.append([int(fine),g,k,*err,radius_err,mass_err,abs(flux/g-1),
                               abs(lapse-control[4]),residual,max(sol.rms_residuals)])
                assert residual>.01
                if fine:
                    assert max(checks[-1][3:11])<.0001
    save(out,'scaling','fine g kappa alpha r_half M M_ell M_ell_over_alpha peak_C lapse flux',rows)
    save(out,'checks','fine g kappa F V C log_lapse radius_rel mass_rel winding lapse frozen_residual bvp',checks)
    print('largest discrepancies',np.max(np.array(checks)[9:,3:],axis=0))


if __name__ == '__main__':
    run(Path(sys.argv[1]))
