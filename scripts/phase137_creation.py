"""Conditional current probes, no physical mass calibration."""
import argparse
import csv
from math import atan, exp, expm1, log, pi
from pathlib import Path

import numpy as np
from scipy.special import roots_laguerre, roots_legendre
from phase134_mass import rows as marked_rows


def bump(x):
    d = np.maximum(1-x*x, 1e-15)
    return np.exp(1-1/d)


def circle(h):
    k = np.arange(1, len(h)//2)
    coeff = np.fft.rfft(h)[1:-1]/len(h)
    mu = 2*pi*k*abs(coeff)**2
    return mu.sum(), k @ mu, mu[0]


def connected(mu, t):
    # Vacuum factor cancels in log-slope ratios.
    return expm1(mu @ np.exp(-t*np.arange(1, len(mu)+1)))


def mode_test():
    theta = 2*pi*np.arange(8192)/8192-pi
    h = bump(theta/0.65)
    k = np.arange(1, len(h)//2)
    hk = np.fft.rfft(h)[1:-1]/len(h)
    for index in (1, 2, 3):
        mu = 2*pi*k*abs(hk)**2
        assert np.all(mu[:index-1] == 0) and mu[index-1] > 0
        slope = log(connected(mu, 20)/connected(mu, 21))
        assert abs(slope-index) < 1e-6
        print("rotation slope", slope)
        hk *= 1-(k/index)**2


def edges(width, separation, amplitude):
    size = 16384
    theta = 2*pi*np.arange(size)/size-pi
    f = bump(2*theta/width)
    f *= amplitude/(2*pi*f.mean())
    shift = round(size*separation/(2*pi))
    derivative = f-np.roll(f, shift)
    k = np.arange(1, size//2)
    coeff = np.fft.rfft(derivative)[1:-1]/(size*1j*k)
    mu = 2*pi*k*abs(coeff)**2
    assert abs(k @ mu - pi*np.mean(derivative**2)) < 1e-10
    assert k @ mu >= amplitude**2/width
    assert abs(log(connected(mu, 20)/connected(mu, 21))-1) < 1e-6
    return np.array([mu.sum(), k @ mu, mu[0]])


def check_edges():
    base = edges(0.4, pi/2, 1)
    apart = edges(0.4, pi, 1)
    assert np.isclose(base[1], apart[1]) and not np.isclose(base[0], apart[0])
    assert np.allclose(edges(0.4, pi/2, 2), 4*base)
    assert np.isclose(edges(0.2, pi/2, 1)[1], 2*base[1])
    print("edge tests M, mean, mu1", base, apart)


def line_test(x, weights):
    u, w = roots_laguerre(64)
    def scaled(t):
        fourier = np.cos(np.outer(u/t, x)) @ weights
        return expm1((w*u) @ fourier**2/(2*pi*t*t))
    target = weights.sum()**2/(2*pi)
    for t in (100, 1000):
        exponent = log(scaled(t)/scaled(2*t))/log(2)
        assert abs(exponent-2) < 2e-4
        assert abs(t*t*scaled(t)/target-1) < 2e-4
        print("line power", t, exponent)


def frame_test(x, w, b, db):
    # Same amplitude and support, different edge shaping h -> h^2.
    minima = []
    for derivative in (db, 2*b*db):
        density = w*derivative**2
        a, c, d = (density @ x**j for j in range(3))
        optimum = np.sqrt(a*d-c*c)/2
        minima.append(optimum)
        # Directly push x to y=(x-center)/scale, including a displaced frame.
        for center, scale in ((c/a, 2*optimum/a), (0.7, 0.4), (-1.5, 2.1)):
            y = (x-center)/scale
            weights = density*scale
            aa, cc, dd = (weights @ y**j for j in range(3))
            assert np.isclose(np.sqrt(aa*dd-cc*cc)/2, optimum)
            assert (aa+dd)/4 >= optimum - 1e-12
            if center == c/a:
                assert np.isclose((aa+dd)/4, optimum)
    assert not np.isclose(*minima)
    print("frame minima at equal height", minima)


def run():
    mode_test()
    check_edges()
    x, w = roots_legendre(512)
    b = bump(x)
    line_test(x, w*b)
    db = -2*x*b/(1-x*x)**2
    frame_test(x, w, b, db)
    theta = 2*pi*np.arange(16384)/16384-pi
    mass, mean, mu1 = circle(bump(np.tan(theta/2)))
    p0 = exp(-mass)

    def probe(t):
        scale = exp(-t)
        ang = 2*np.arctan(scale*x)
        jac = 2*scale/(1+(scale*x)**2)
        first = np.sum(w*b*jac*np.exp(-1j*ang))/(2*pi)
        energy = 0.5*np.sum(w*db**2/jac)
        return energy, 2*pi*abs(first)**2

    assert np.allclose(probe(0), (mean, mu1), rtol=1e-10)
    for t in (0., 1., 2., 3.):
        vals = circle(bump(np.tan(theta/2)*exp(t)))
        assert np.allclose(vals, (mass, *probe(t)), rtol=1e-8, atol=1e-12)
    rows = []
    # A deliberately chosen frame challenge, not a source-to-detector law.
    for shape, k, length, *_ in marked_rows():
        energy, first = probe(length)
        assert first > 0 and energy >= 2/(4*atan(exp(-length)))
        assert 0 < p0*first < 1-p0
        rows.append([shape, k, length, p0, mean, p0*mu1, energy, p0*first])
    assert len(rows) == 52
    print("first and last regular controls", rows[0], rows[3])
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    data = run()
    if args.out:
        with args.out.open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["shape", "word", "length", "vacuum_probability",
                             "fixed_mean", "fixed_level1_probability",
                             "dilated_mean", "dilated_level1_probability"])
            writer.writerows(data)
