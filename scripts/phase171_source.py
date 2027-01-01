"""First nonlinear mean response to a difference of squeezed covariances."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal
from phase171 import normalize, profile, potential, base


def test(sol, wall, h, dt, rows):
    x = h*np.arange(1, round(wall/h))
    lam, U = eigh_tridiagonal(2/h**2+potential(sol, x, False),
                              np.full(len(x)-1, -1/h**2))
    w = np.sqrt(lam)
    i = round(.4/h)-1
    F = sol.sol(np.log(x))[0]
    p = base.qp(F)
    pp = -2*np.sin(2*F)/np.pi
    ppp = -4*np.cos(2*F)/np.pi
    curvature = -4*np.sin(2*F)+(3*p*pp+base.charge(F)*ppp)/x**2
    f = normalize(x*x*np.maximum(1-(x/.8)**2, 0)**5)
    b = U.T@f
    raw = (U[i]**2)@(1/(2*w))/h
    times = np.arange(round(12/dt))*dt+dt/2
    c = np.cos(np.outer(w, times))
    s = np.sin(np.outer(w, times))
    q = U@(b[:, None]*c)
    qx = U@((b/(2*w))[:, None]*c)
    qp = U@((b/w)[:, None]*s)
    qpp = U@((b/2)[:, None]*s)
    ct, st = np.cos(w*dt), np.sin(w*dt)
    for factor in (2., .5):
        r, t = factor-1, 1/factor-1
        dv = (2*r*q*qx+r*r*(b/w@b/2)*q*q+
              2*t*qp*qpp+t*t*(b*w@b/2)*qp*qp)/h
        source = -curvature[:, None]*dv/(2*x[:, None]**3)
        modal = U.T@source
        y = np.zeros_like(w)
        v = np.zeros_like(w)
        initial = (2*r*f[i]*(U[i]@(b/(2*w)))+r*r*(b/w@b/2)*f[i]**2)/h
        for j in range(len(times)):
            force = modal[:, j]
            y, v = (ct*y+st/w*v+2*np.sin(w*dt/2)**2/lam*force,
                    -w*st*y+ct*v+st/w*force)
            if (j+1) % round(.1/dt) == 0:
                rows.append([wall, h, dt, factor, (j+1)*dt, raw, initial,
                             curvature[i], source[i, j], U[i]@y])
        print(wall, h, dt, factor, initial, max(abs(np.array(rows[-120:])[:, -1])), rows[-1][-1])


def run(out):
    sol = profile()
    rows = []
    for wall in (12, 18):
        for h in (.04, .02, .01):
            for dt in (.025, .0125):
                test(sol, wall, h, dt, rows)
    base.save(out, 'source', 'wall step dt squeeze time vacuum_X delta_X_initial curvature source_mid scaled_mean', rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
