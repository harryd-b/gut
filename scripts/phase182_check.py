"""Numerical cross-checks and conversion of radial results to physical scales."""
from pathlib import Path
import sys
import numpy as np
from phase182_targets import alpha, age, electron, h
from phase161 import save


def run(out):
    def read(name):
        return np.genfromtxt(out/name,delimiter=',',names=True)
    a,b = read('live_coarse.csv'),read('live_fine.csv')
    old = np.loadtxt(out.parent/'phase169/fine.csv',delimiter=',',skiprows=1)
    assert np.all(a['kappa']==b['kappa']) and min(b['min_N'])>0
    assert max(abs(a['gamma']/b['gamma']-1))<1e-5
    for row in b[:2]:
        orig = old[old[:,0]==row['kappa']][0]
        assert abs(row['gamma']/orig[3]-1)<1e-5
    v,w = read('barrier_coarse.csv'),read('barrier_fine.csv')
    assert max(abs(v['action']/w['action']-1))<1e-5
    assert np.all(w['floor']<w['peak'])
    assert np.all((w['minimum']<w['maximum'])&(w['maximum']<w['exit']))
    unit = 5.391247e-44*np.sqrt(alpha/b['kappa'])
    mass = np.sqrt(alpha*b['kappa'])*b['mass']
    tau = unit/b['gamma']
    rows = np.column_stack([b['kappa'],mass,unit,tau,age/tau,age*electron/h/b['cycles']])
    print('last row',rows[-1])
    print('max relative gamma change',max(abs(a['gamma']/b['gamma']-1)))
    save(out,'scales','kappa mass_planck length_time_s amplitude_s age_over_amplitude electron_phase_cycles_over_cycles',rows)

    # Null configurations for the leading photon -> three sigma vertex.
    # In the positive-energy collinear limit its momentum determinant vanishes.
    rng = np.random.default_rng(182)
    for _ in range(100):
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        eps = np.r_[0.,np.cross(n,rng.normal(size=3))]
        for energy in [1e-3,1,1e3]:
            p = energy*np.r_[1.,n]
            final = rng.dirichlet(np.ones(3))[:,None]*p
            np.testing.assert_allclose(final.sum(axis=0),p)
            assert abs(np.linalg.det(np.vstack([eps,final])))<1e-20*energy**3
    # Control with timelike parent and non-collinear massless daughters.
    tri = np.array([[1,1,0,0],[1,0,1,0],[np.sqrt(2),-1,-1,0]])
    assert abs(np.linalg.det(np.vstack([[0,0,0,1],tri])))>1


if __name__=='__main__':
    run(Path(sys.argv[1]))
