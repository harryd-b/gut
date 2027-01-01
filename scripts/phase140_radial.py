"""Check the radial ODE against direct angle averages on the cover."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre


def check(lam):
    # Upper half-plane y**p has -Delta eigenvalue p*(1-p).
    # From i, the endpoint height after s is 1/(cosh s - cos(theta) sinh s).
    p = .5 + np.sqrt(complex(.25-lam))
    z, weights = roots_legendre(1024)
    angles = np.pi*(z+1)/2
    times = np.linspace(.1, 7, 70)
    base = np.exp(-times[:, None]) + 2*np.sinh(times[:, None])*np.sin(angles/2)**2
    avg = (base**(-p)) @ (weights/2)
    start = 1e-5
    sol = solve_ivp(lambda t, y: (y[1], -lam*y[0]-y[1]/np.tanh(t)),
                    (start, times[-1]), [1-lam*start**2/4, -lam*start/2],
                    t_eval=times, method="DOP853", rtol=1e-12, atol=1e-14)
    assert sol.success
    error = np.max(abs(avg-sol.y[0]))
    assert error < 1e-8
    print(lam, error)


if __name__ == "__main__":
    for value in (0, .1, .25, .26, 1, 4, 16):
        check(value)
