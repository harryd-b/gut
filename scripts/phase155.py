"""Electron consistency checks. SI inputs from NIST 2022 CODATA."""
import csv
import sys
from pathlib import Path
from math import pi, sqrt, isclose
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq

h, c, e = 6.62607015e-34, 299792458., 1.602176634e-19
m, G, eps = 9.1093837139e-31, 6.67430e-11, 8.8541878188e-12
g, alpha, moment = 2.00231930436092, .0072973525643, 9.2847646917e-24
hb = h/(2*pi)
mu0 = 1/(eps*c*c)
energy = m*c*c
lc = hb/(m*c)
mp = sqrt(hb*c/G)
lp = hb/(mp*c)


def save(out, name, columns, rows):
    with (out / (name+'.csv')).open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def scales(out):
    def exterior(R):
        return e**2/(8*pi*eps*R), mu0*moment**2/(12*pi*R**3)

    def reduced(x):
        return alpha/(2*x), alpha*g*g/(48*x**3)

    def bound(factor):
        return brentq(lambda x: factor*sum(reduced(x))-1, .001, 2, xtol=1e-14)
    charge_radius = e**2/(8*pi*eps*energy)
    flow_radius = 2*moment/(e*c)
    rows = []
    def check(label, unit, a, b):
        if not isclose(a,b,rel_tol=1e-8,abs_tol=0):
            raise ValueError((label,a,b))
        rows.append((label,unit,a,b,abs(a/b-1)))
    check('rest','MeV',energy/(e*1e6),.51099895069)
    check('alpha','1',e**2/(4*pi*eps*hb*c),alpha)
    check('reduced_Compton','m',lc,197.3269804e-15/.51099895069)
    check('magnetic_moment_magnitude','J/T',moment,g*e*hb/(4*m))
    check('spin_splitting','Hz/T',2*moment/h,g*e/(4*pi*m))
    check('gravity','1',G*m*m/(hb*c),(m/mp)**2)
    check('electric_over_gravity','1',e**2/(4*pi*eps*G*m*m),alpha*(mp/m)**2)
    check('matched_number','1',.62*hb*c/(G*m*m),.62*(mp/m)**2)
    check('ceiling_number','1',.65300302105*hb*c/(G*m*m),.65300302105*(mp/m)**2)
    check('single_unit_beta','1',(lp/(sqrt(3.8391361261)*lc))**2,
          (m/mp)**2/3.8391361261)
    check('electric_radius','m',charge_radius,alpha*lc/2)
    check('current_radius','m',flow_radius,g*lc/2)
    check('radius_ratio','1',flow_radius/charge_radius,g/alpha)
    for factor, name in [(1,'field_bound'),(4/3,'stress_bound')]:
        x = brentq(lambda y: factor*sum(exterior(y*lc))/energy-1,.001,2,xtol=1e-14)
        check(name,'m',x*lc,bound(factor)*lc)
    for name,r in [('charge',charge_radius),('flow',flow_radius)]:
        for i,k in enumerate(('electric','magnetic')):
            check(k+'_at_'+name,'rest_units',exterior(r)[i]/energy,reduced(r/lc)[i])
    save(out,'scales','quantity unit SI_route alternate relative_difference',rows)
    for label,unit,a,_,_ in rows:
        print(label,format(a,'.10g'),unit)


def spin(out):
    rows = []
    for q in (-1,1,-3,0,-2):
        weight = q*q/2
        phase = np.exp(2j*pi*weight)
        if abs(phase-(-1)**q)>1e-12:
            raise ValueError(q)
        rows.append((q,weight,round(phase.real),1))
    save(out,'sectors','q weight rigid_phase ground_multiplicity',rows)
    # Construct ladder matrices directly in the Jz basis.
    tests = []
    for j in (.5,1.5):
        z = np.arange(-j,j+1)
        plus = np.diag(np.sqrt((j-z[:-1])*(j+z[:-1]+1)), -1)
        J = [(plus+plus.T)/2,(plus-plus.T)/(2j),np.diag(z)]
        I = np.eye(len(z))
        def norm(a):
            return np.linalg.norm(a,ord=2)
        err = max(norm(x@y-y@x-1j*w) for x,y,w in
                  [(J[i],J[(i+1)%3],J[(i+2)%3]) for i in range(3)])
        central = max(norm(expm(-2j*pi*x)+I) for x in J)
        casimir = norm(sum(x@x for x in J)-j*(j+1)*I)
        if max(err,central,casimir)>1e-12:
            raise ValueError(j)
        for tag,Q in [('same',-I),('opposite',np.diag([-1.,1.]))] if j==.5 else [('same',-I)]:
            mismatch = max(norm(x@Q-Q@x) for x in J)
            if abs(mismatch-(tag=='opposite'))>1e-12:
                raise ValueError(tag)
            tests.append((j,tag,err,central,casimir,mismatch))
    save(out,'rotations','j charge algebra_error full_turn_error casimir_error charge_commutator',tests)


def dilation(out):
    # Unit step derivative exp(-x^2/s^2)/(sqrt(pi)*s); compare to analytic energy.
    rows = []
    for s in (.25,.5,1,2,4,8,16):
        d = lambda x: np.exp(-(x/s)**2)/(np.sqrt(pi)*s)
        step = quad(d,-12*s,12*s,epsabs=1e-13)[0]
        price = quad(lambda x: d(x)**2/2,-12*s,12*s,epsabs=1e-13)[0]
        exact = 1/(2*sqrt(2*pi)*s)
        if abs(step-1)>1e-12 or abs(price/exact-1)>1e-12:
            raise ValueError(s)
        rows.append((s,step,price,exact))
    save(out,'dilation','width step price analytic',rows)


if __name__=='__main__':
    target = Path(sys.argv[1])
    target.mkdir(exist_ok=True,parents=True)
    spin(target)
    dilation(target)
    scales(target)
