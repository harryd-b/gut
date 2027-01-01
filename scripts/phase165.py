"""Phase 165. Numerical checks in the units of the respective models."""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import exp1, roots_laguerre


def save(out, name, header, rows):
    with (out/(name+'.csv')).open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def algebra():
    for n in (32, 64, 128):
        r = np.diag(np.arange(1., n), -1)
        a, b = (r+r.T)/2, (r-r.T)/2
        l = np.diag(np.arange(n)+.5)
        p, k = l-a, l+a
        comm = p@k-k@p
        sym = (p@k+k@p)/2
        error = max(np.max(abs(e[:, :-2])) for e in
                    (b@p-p@b-p, b@k-k@b+k, comm-2*b, sym+b@b+np.eye(n)/4))
        inverse = np.linalg.solve(p, np.eye(n)[:, 0])[0]
        theory = 2*np.sum(1/np.arange(1., n+1))
        assert error < 1e-10 and abs(inverse-theory) < 1e-9
        assert np.linalg.norm(comm[:, 0]) == 1 and sym[2, 0] == -.5
        yield n, error, np.linalg.norm(comm[:, 0]), sym[2, 0], inverse, theory


def cutoffs():
    for power in range(1, 9):
        eps = 10.**(-power)
        # Log coordinate x=exp(t) resolves the endpoint through x=40.
        value = quad(lambda t: 2*np.exp(-2*np.exp(t)), np.log(eps), np.log(40),
                     epsabs=1e-12, epsrel=1e-12)[0]
        theory = 2*exp1(2*eps)
        assert abs(value-theory) < 1e-10
        yield eps, value, theory, -np.expm1(-2*eps)


def packets():
    for n in (32, 64, 128):
        t, w = roots_laguerre(n)
        x = t/2
        weights = 2*x*x*w
        assert abs(weights.sum()-1) < 1e-12
        for mass in (.5, 1., 2.):
            y = mass**2/x
            energy, momentum = (x+y)/2, (x-y)/2
            err = max(abs(energy**2-momentum**2-mass**2))
            mean = weights@energy
            assert err < 1e-9 and abs(mean-(1.5+mass**2)/2) < 1e-11
            yield n, mass, weights@x, weights@(1/x), mean, err


def doubled():
    for n in (32, 64, 128):
        t, w = roots_laguerre(n)
        x, y = t[:, None]/2, t[None, :]/2
        product = ((x+y)/2)**2-((x-y)/2)**2
        mean = w@product@w
        var = w@((product-mean)**2)@w
        assert abs(mean-.25) < 1e-11 and abs(var-3/16) < 1e-11
        yield n, mean, var


def classical():
    with Path('data/phase161/radial.csv').open() as stream:
        for row in csv.DictReader(stream):
            m = float(row['I'])/2
            stress = (float(row['IC'])-float(row['I2']))/6
            for v in (-.99, -.9, -.5, 0., .5, .9, .99):
                gamma = 1/np.sqrt(1-v*v)
                energy = gamma*(m+v*v*stress)
                momentum = gamma*v*(m+stress)
                delta = energy**2-momentum**2-m*m
                assert abs(delta+v*v*stress**2) < 1e-11
                yield row['outer'], v, m, stress, energy, momentum, delta


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    for test, header in (
        (algebra, 'depth algebra_error comm_norm sym20 inverse harmonic'),
        (cutoffs, 'epsilon inverse_integral exact omitted_weight'),
        (packets, 'depth input_mass mean_x mean_inverse mean_energy shell_error'),
        (doubled, 'depth mean_product variance_product'),
        (classical, 'radius velocity rest stress energy momentum shell_difference')):
        rows = list(test())
        save(out, test.__name__, header, rows)
        print(test.__name__, rows[0], rows[-1])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
