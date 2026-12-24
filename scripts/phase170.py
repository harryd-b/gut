"""Two-window gap return and a distinct modular weak-link control."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipk, eval_legendre, expit
from phase150_core import mehler, panels
from phase161 import save

pi = np.pi


def windows(z, order):
    theta = np.arccos(1-2*z)
    # w <= 26/theta, with small panels to resolve the oscillatory transform.
    w, wt = panels(order, int(np.ceil(26/theta)), 1)
    inv = np.exp(-theta*w)/abs(mehler(z, w, order))
    rho = 2*np.tanh(pi*w)/(pi*w)*inv**2
    weight = 2*wt*rho
    norm = weight.sum()
    exact = 2*ellipk(1-z)/ellipk(z)
    assert abs(norm/exact-1) < 1e-7
    assert max(np.diff(rho)) < 1e-10
    def corr(s):
        return (weight@np.cos(2*pi*w*s))/norm
    def cap(nu):
        return eval_legendre(nu, 1-2*z)
    nearest = brentq(cap, 0., .5) if cap(.5) < 0 else .5
    stop = 2.
    while corr(stop) > .5:
        stop *= 2
        if stop > 8:
            raise ValueError('Unresolved half-return time')
    half = brentq(lambda s: corr(s)-.5, 0., stop)
    times = np.linspace(0, 2, 201)
    returns = np.array([corr(s) for s in times])
    assert np.min(returns) > -1e-8 and np.max(np.diff(returns)) < 1e-8
    return [order, z, norm, norm/exact-1, nearest, half, corr(1.)], returns


def chain(e):
    h = np.zeros((128, 128))
    links = np.ones(len(h)-1)
    links[1] = e
    h += np.diag(links, 1)+np.diag(links, -1)
    lam, basis = np.linalg.eigh(h)
    occupation = (basis**2)@expit(-lam)
    error = np.max(abs(occupation-.5))
    assert error < 1.e-12
    g = np.sqrt((-1-1j*np.sqrt(4/(1-e*e)-1))/2)
    omega = g.real*(1+np.sqrt(1-e*e))
    gamma = -g.imag*e*e/(1+np.sqrt(1-e*e))
    pole = omega-1j*gamma
    residual = abs(pole*(pole-e*e*g)-1)
    assert residual < 1e-13 and abs(g)>1 and gamma>0

    def density(x):
        surface = (x-1j*np.sqrt(4-x*x))/2
        # Equivalent factored real denominator avoids x*x-1 cancellation.
        denominator = (x-1)*(x+1)-x*e*e*surface
        return -e*e*surface.imag/(pi*abs(denominator)**2)

    left = density(omega-gamma)/density(omega)
    right = density(omega+gamma)/density(omega)
    return [e, error, omega, gamma, omega/(2*pi*gamma), residual, left, right]


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    shapes = [('development', 1-(np.sinh(.10)/np.sinh(.35))**2),
              ('second', 1-(np.sinh(.115)/np.sinh(.42))**2)]
    shapes += [(str(z), z) for z in (.01, .1, .5, .9, .99, .9999, .99999999)]
    rows, curves = [], []
    for label, z in shapes:
        coarse, c = windows(z, 96)
        fine, f = windows(z, 192)
        err = max(abs(c-f))
        print(label, *fine, 'refinement', err)
        assert err < 1e-7 and abs(coarse[5]-fine[5]) < 1e-7
        rows.extend([[label]+row for row in (coarse, fine)])
        curves.extend([label, t, value] for t, value in zip(np.linspace(0, 2, 201), f))
    save(out, 'windows', 'shape order z mass relative_error nearest half_time at_one', rows)
    save(out, 'curves', 'shape time return', curves)
    controls = [chain(e) for e in (.8, .5, .2, .1, .01, .001, .0001)]
    save(out, 'control', 'link marginal_error omega gamma cycles residual half_left half_right', controls)
    print(*controls[-1])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
