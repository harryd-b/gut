"""Compare slow spin-down and fixed internal-charge trial data."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from phase182_targets import alpha,electron,h,year,age
from phase161 import save


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    row = np.loadtxt(Path(__file__).resolve().parents[1]/'data/phase161/moment.csv',
                     delimiter=',',skiprows=1)[-1]
    mu = row[1]/2
    inertia = row[3]+row[4]/3
    C = np.loadtxt(out/'tail.csv',delimiter=',',skiprows=1)[-1,1]
    ell = alpha*mu*h/(2*np.pi*electron)
    coeff = inertia/(2*C*C)
    spin = 2*alpha*inertia/3
    omega = np.sqrt(coeff*ell/age)
    values = [ell,coeff,omega,omega/(2*np.pi*ell),inertia*omega**2/(3*mu),
              spin*omega,.5/spin,alpha*mu]
    print('scales',*values)
    save(out,'scale','ell_seconds coefficient omega_half_age Hz energy_fraction J_hbar formal_half_spin_omega rest_phase_omega',[values])
    # Dimensionless unit internal charge in an equatorial target S2.
    # f=1. Shell data have compact support and exactly zero volume current.
    r = np.linspace(1,2,4001)
    b = ((r-1)*(2-r))**4
    db = 4*((r-1)*(2-r))**3*(3-2*r)
    norm = np.sqrt(4*np.pi*simpson(r*r*b*b,x=r))
    b,db = b/norm,db/norm
    rows = []
    for R in [1,2,4,8,16,32,64,128]:
        amp = b/R
        charge = 4*np.pi*R**3*simpson(r*r*amp**2/R,x=r)
        energy = 2*np.pi*R**3*simpson(r*r*(amp**2/R**2+
                         (db/R**2)**2/(1-amp**2)),x=r)
        assert abs(charge-1)<1e-12 and max(amp)<1
        rows.append([R,charge,energy,R*energy])
    print('shell',rows[0],rows[-1])
    save(out,'shell','radius charge energy scaled_energy',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
