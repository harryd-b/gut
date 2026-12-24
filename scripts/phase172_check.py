"""Localized shape checks independent of the dilation family."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import simpson
from phase172 import base, profile, pi, terms, potential


def run(out):
    sol = profile()
    row = np.loadtxt(out/'bulk.csv', delimiter=',', skiprows=1, usecols=(2,3,4,5))[-2]
    A, B, i2, ic = row
    a, b = B/i2, -(A+2*B)/ic
    rows = []
    for center in (.2, .4, .6, 1.):
        x = np.linspace(center-.05, center+.05, 4001)
        f, v = sol.sol(np.log(x))
        u = (x-center)/.05
        test = (1-u*u)**5
        derivative = -10*u*(1-u*u)**4/.05

        def energy(t):
            F = f+t*test
            q = terms(F)[0]
            local = a*((v+t*x*derivative)**2+2*np.sin(F)**2)+b*(q/x)**2
            return simpson(sum(potential(F, x))/(4*pi)+local, x=x)

        q, p, z, dz, ddz = terms(f)
        wf = -4*np.sin(2*f)+dz/x**2
        wff = -8*np.cos(2*f)+ddz/x**2
        weight = simpson((x*test)**2, x=x)
        grad = simpson(test*(wf/(4*pi)+2*(b-a)*q*p)/x**2, x=x)
        shift = simpson(test**2*(wff/(4*pi)+2*(b-a)*z)/x**2, x=x)/weight
        # Remove the kinetic rescaling by subtracting twice a times the original form.
        old = simpson((x*derivative)**2+(2*np.cos(2*f)+z/x**2)*test**2, x=x)
        for eps in (.0002, .0001):
            plus, minus = energy(eps), energy(-eps)
            fd1 = (plus-minus)/(2*eps)
            fd2 = ((plus+minus-2*energy(0))/eps**2-2*a*old)/weight
            assert abs(fd1-grad) < 2e-6 and abs(fd2-shift) < 2e-4*max(1, abs(shift))
            rows.append([center, eps, grad, fd1, shift, fd2])
    base.save(out, 'annuli', 'center step gradient fd_gradient scaled_shift fd_shift', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
