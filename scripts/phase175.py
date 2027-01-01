"""Time-averaged Maxwell power for specified small displacements."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from scipy.special import spherical_jn
from phase172 import profile, terms

pi = np.pi


def integrate(sol, n, radius):
    y = np.linspace(-12, np.log(radius), n)
    x = np.exp(y)
    f, v = sol.sol(y)
    q, qp = terms(f)[:2]
    vy = np.sin(2*f) + q*qp/x**2 - v
    w = 1/(1+x*x)
    h = qp*v*w
    dh = w*(qp*vy-2*np.sin(2*f)*v*v/pi)-2*(1-w)*h
    def moment(a):
        return simpson(a, x=y)
    assert abs(moment(qp*v)-1) < 1e-8
    assert abs(moment(dh)) < 1e-9
    mu, weights = np.polynomial.legendre.leggauss(128)
    # Integrate the transverse projection independently of the closed forms.
    obs = np.array([np.sqrt(1-mu**2), np.zeros_like(mu), mu]).T
    factors = []
    for b in (np.eye(3), np.array([[0,-1,0],[1,0,0],[0,0,0]]),
              np.diag([-.5,-.5,1])):
        field = np.cross(obs,obs@b.T)
        factors.append(weights@(field*field).sum(axis=1)/(16*pi))
    np.testing.assert_allclose(factors, [0,1/(12*pi),3/(80*pi)], atol=1e-15)
    rows = []
    for k in (.001, *[1.39444*s for s in (.25,.5,1.,2.)]):
        z = k*x
        overlap = moment(h*x*spherical_jn(1,z))
        # Direct source angular integral for exp(-i k n.x).
        direct = moment(h*x*(np.sin(z[:,None]*mu)@(mu*weights/2)))
        assert abs(overlap-direct) < 1e-11
        # Fourier density at n = z axis for identity and quadrupole.
        radial = -moment(dh*spherical_jn(0,z))
        quad = moment((dh-3*h)*spherical_jn(2,z))
        err = max(abs(radial+k*overlap),abs(quad+k*overlap))
        assert err < 1e-10
        powers = k**4*overlap**2*np.array(factors)
        low = k*moment(h*x*x)/3
        if k == .001:
            assert abs(overlap/low-1) < 1e-6
        rows.append([n,radius,k,overlap,direct,err,overlap/low,*powers])
    return rows


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    sol = profile()
    a,b = [integrate(sol,*grid) for grid in ((3001,32),(6001,56))]
    np.testing.assert_allclose(np.array(a)[:,7:],np.array(b)[:,7:],rtol=1e-7,atol=0)
    with (out/'radiation.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('points radius k overlap direct continuity_error low_ratio radial M1 E2'.split())
        writer.writerows(a+b)
    for row in b:
        print(*row)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
