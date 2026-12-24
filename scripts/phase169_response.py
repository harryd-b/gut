"""Check instantaneous metric response and the radial escape barrier."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from phase169 import static, wave, base


def constraints(y, f, v, k):
    x = np.exp(y)
    loga = cumulative_simpson(v*v, x=y, initial=0)
    loga = k*(loga-loga[-1])
    a = np.exp(loga)
    source = v*v+2*np.sin(f)**2+(base.charge(f)/x)**2
    # (x A C)_y = k x A (V^2+U) on a momentarily static slice.
    c = k*cumulative_simpson(x*a*source, x=y, initial=0)/(x*a)
    return loga, c


def run(out):
    prev = None
    rows = []
    y = np.linspace(-12, 10, 44001)
    x = np.exp(y)
    for k, _, omega in np.loadtxt(out/'fine.csv', delimiter=',', skiprows=1)[:, :3]:
        prev = static(k, prev, True)
        f, v, c, a = prev.sol(y)
        B, _, D = wave(x, (f, v, c, a), k)
        pot = B*B*D/x**2
        crossings = np.where(np.diff((pot > omega**2).astype(int)))[0]
        barrier = 0.
        if len(crossings) >= 3:
            i, j = crossings[-2:]
            barrier = max(pot[i:j+1])/omega**2
        # Localized angular-profile shift with zero endpoint data.
        t = y-np.log(.5)
        eta = np.exp(-2*t*t)
        deta = -4*t*eta
        predicted = -2*k*simpson(v*deta, x=y)
        dc = 2*k*(1-c)*v*eta
        for step in (.0001, .00005):
            ap, cp = constraints(y, f+step*eta, v+step*deta, k)
            am, cm = constraints(y, f-step*eta, v-step*deta, k)
            actual = (ap[0]-am[0])/(2*step)
            error = max(abs((cp-cm)/(2*step)-dc))
            assert abs(predicted-actual) < 1e-7 and error < 1e-6, (k, predicted, actual, error)
            rows.append([k, step, predicted, actual, error, len(crossings), barrier])
    base.save(out, 'response', 'kappa step center_response measured max_C_error crossings barrier_ratio', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
