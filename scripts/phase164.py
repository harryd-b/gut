"""Moving frame, restricted modular response and continuous gap controls."""
import csv
from pathlib import Path
import sys

import numpy as np
from phase150_core import ellipk, mehler, panels, pi


def save(out, name, header, rows):
    with (out/(name+'.csv')).open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def frames():
    for b in (.25, 1., 4.):
        a = np.array([[1+b, 1-b], [1-b, 1+b]])/2
        for s in (-2., -1., 0., 1., 2.):
            transform = np.diag(np.exp([s, -s]))
            moving = transform@a@transform.T
            back = np.linalg.inv(transform)
            err = np.max(abs(back@moving@back.T-a))
            assert err < 1e-12
            yield b, s, moving[0, 0], moving[0, 0]*np.exp(-2*s), err


def reduce_first(r):
    return r.reshape(2, 2, 2, 2).trace(axis1=1, axis2=3)


def log_matrix(r):
    p, v = np.linalg.eigh(r)
    assert p.min() > 0
    return (v*np.log(p))@v.conj().T


def curvature(r, t, step):
    def entropy(a):
        return np.trace(a@(log_matrix(a)-log_matrix(r))).real
    return (entropy(r+step*t)+entropy(r-step*t)-2*entropy(r))/step**2


def detector():
    y = np.zeros((4, 4), complex)
    y[0, 3], y[3, 0] = -1j, 1j
    for c in (0., .1, .125, .2, .25):
        r = np.diag([5., 1., 1., 1.])/8
        r[0, 3] = r[3, 0] = c
        p, v = np.linalg.eigh(r)
        pt = r.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
        minimum = np.linalg.eigvalsh(pt)[0]
        assert abs(minimum-(.125-c)) < 1e-12
        d = np.hypot(.25, c)
        omega = np.log((.375+d)/(.375-d))
        for phase in np.linspace(0, 2*pi, 33):
            u = (v*np.exp(1j*phase*np.log(p)/omega))@v.T
            t = u@y@u.conj().T
            z = -c*np.sin(phase)/d
            assert np.max(abs(reduce_first(t)-np.diag([z, -z]))) < 1e-12
            full, local = omega/d, 16*z*z/3
            for h in (.001, .0005):
                a = curvature(r, t, h)
                b = curvature(reduce_first(r), reduce_first(t), h)
                yield c, minimum, omega, phase/omega, 2*z, full, local, h, a, b


def windows():
    for label, c, r in [('dev', .35, .1), ('fresh', .42, .115)]:
        z = 1-(np.sinh(r)/np.sinh(c))**2
        theta = np.arccos(1-2*z)
        exact = 2*ellipk(1-z)/ellipk(z)
        previous = None
        for n, cut in [(64, 32), (128, 64)]:
            w, q = panels(n, cut, 4)
            inv = np.exp(-theta*w)/abs(mehler(z, w, n))
            measure = 4*q*np.tanh(pi*w)*inv**2/(pi*w)
            norm = sum(measure)
            assert abs(norm-exact) < 1e-9
            measure /= norm
            k = 2*pi*w
            m2, m4 = measure@k**2, measure@k**4
            period = 2*pi/np.sqrt(m2)
            value = measure@np.cos(k*period)
            result = np.array([norm, m2, m4, m4-m2*m2, period, value])
            if previous is not None:
                assert np.allclose(result, previous, rtol=1e-8, atol=1e-9)
            previous = result
            yield label, n, cut, *result


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    save(out, 'frame', 'b time fixed moving pullback_error', frames())
    rows = list(detector())
    save(out, 'probe', 'c pt_min omega time response full local step full_fd local_fd', rows)
    for c, _, omega, _, response, full, local, *_ in rows[16::66]:
        print(c, omega, response, full, local)
    for h in (.001, .0005):
        print(h, max(abs(row[i]-row[i+3]) for row in rows if row[7] == h for i in (5, 6)))
    gap = list(windows())
    save(out, 'gap', 'pair order cutoff norm M2 M4 variance period return', gap)
    for row in gap:
        print(*row)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
