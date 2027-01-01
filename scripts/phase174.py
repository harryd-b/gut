"""Coefficients in units c^2/(384 pi^2), c = g/(2 pi^2 f^3)."""
import csv
from itertools import product
from pathlib import Path
import sys
import numpy as np
from phase173 import e3, e4, curl, pair

channels = ((0,1,2,3), (0,2,1,3), (0,3,1,2))


def momenta(s, z):
    n = np.array([np.sqrt(1-z*z), 0., z])
    p = np.sqrt(s)/2*np.array([[1,0,0,1], [1,0,0,-1], [-1,*(-n)], [-1,*n]])
    np.testing.assert_allclose(p.sum(axis=0), 0, atol=1e-14)
    np.testing.assert_allclose(p[:,0]**2, (p[:,1:]**2).sum(axis=1))
    return p


def heat(p, order):
    # Strip internal epsilon factors using one common intermediate index.
    w = p.astype(complex)
    w[:,0] *= 1j
    def curvature(a, b):
        t = np.einsum('mijk,j,k->mi', e4, 1j*w[a], 1j*w[b])
        dk = np.zeros((1,4,4,7,7), complex)
        dk[0,:,:,0,3:] = np.einsum('i,mj->ijm', 1j*(w[a]+w[b]), 1j*t)
        dk[0,:,:,3:,0] = -dk[0,:,:,0,3:]
        return np.zeros((1,7,7)), -.5*curl(dk)
    # Two orderings, minus Euclidean action, minus proper-time sign,
    # divide by two for log squared scale.
    return 24*pair(curvature(*order[:2]), curvature(*order[2:]))[0]


def cut(s, z):
    # Direct integration of two physical tree amplitudes, c=1.
    a,b,d,e = momenta(s,z)
    nodes, weights = np.polynomial.legendre.leggauss(6)
    integral = 0.
    for u, weight in zip(nodes, weights):
        for phi in np.arange(12)*np.pi/6:
            v = np.sqrt(1-u*u)
            n = np.array([v*np.cos(phi),v*np.sin(phi),u])
            photon = np.sqrt(s)/2*np.array([1,*n])
            scalar = a+b-photon
            y = np.array([-np.sin(phi),np.cos(phi),0.])
            def tree(pair, pol):
                return np.linalg.det(np.stack([*pair,scalar,pol]))
            for legs in ((a,b),(-d,-e)):
                assert abs(tree(legs, photon)) < 1e-12*s**2
            for pol in (y, np.cross(n,y)):
                eps = np.r_[0.,pol]
                integral += weight*np.pi/6*tree((a,b),eps)*tree((-d,-e),eps)
    im = integral/(2*32*np.pi**2)
    return im/np.pi*(384*np.pi**2)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    labels = list(product(range(3), repeat=4))
    factors = np.array([[e3[a,b]@e3[d,e] for perm in channels
                         for a,b,d,e in [tuple(l[i] for i in perm)]] for l in labels])
    # Two massless propagators, epsilon vertices linear in each external
    # direction in the pair rest frame. Continue the measured angular slope.
    slope = cut(1.,1.)
    assert abs(slope-1) < 1e-12
    rows = []
    errors = []
    for s,z in product((.25,1.,4.),(-1.,-.6,0.,.6,1.)):
        p = momenta(s,z)
        t,u = -s*(1-z)/2,-s*(1+z)/2
        measured = cut(s,z)
        assert abs(measured-slope*s**3*z) < 1e-12*s**3
        projected = np.array([heat(p,order) for order in channels])
        crossed = slope*np.array([s*s*(t-u), t*t*(s-u), u*u*(s-t)])
        errors.append(np.max(abs(projected-crossed))/s**3)
        assert errors[-1] < 1e-12
        full = factors*projected
        np.testing.assert_allclose(full.sum(1), factors@crossed, atol=1e-12*s**3)
        for label,row in zip(labels, full):
            if label in ((0,0,0,0),(0,1,0,1),(0,1,1,0),(0,0,1,1)):
                rows.append([s,z,''.join(str(i+1) for i in label),*row,row.sum(),
                             factors[labels.index(label),0]*measured])
    with (out/'channels.csv').open('w', newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('s cos_theta modes heat_s heat_t heat_u total cut_s'.split())
        writer.writerows(rows)
    print('kinematics',len(errors),'flavours',len(labels),'max scaled discrepancy',max(errors))


if __name__ == '__main__':
    run(Path(sys.argv[1]))
