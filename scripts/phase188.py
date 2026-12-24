"""Phase 188. Classical electric structure and a conditional atomic test."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, solve_bvp
from scipy.optimize import brentq
from scipy.constants import h, elementary_charge
import phase161 as base

data = Path(__file__).resolve().parents[1]/'data'
# CODATA 2022 central values, MeV and fm
me, mp, alpha, hc = .51099895069, 938.27208943, .0072973525643, 197.3269804593025
MHz_per_MeV = elementary_charge/h
mu = me*mp/(me+mp)
bohr = hc/(alpha*mu)
rp_H, dr_H, rp_mu = .833, .010, .84087


def load(phase,name):
    return np.atleast_1d(np.genfromtxt(data/f'phase{phase}'/(name+'.csv'),
                                      names=True,delimiter=','))


def profile(inner, outer, tol, n):
    grid = np.linspace(np.log(inner), np.log(outer), 701)
    sol = solve_bvp(base.rhs,base.boundary,grid,base.trial(np.exp(grid)/.4),
                    tol=tol,max_nodes=50000)
    if not sol.success:
        raise RuntimeError(sol.message)
    y = np.linspace(grid[0],grid[-1],n+1)
    x = np.exp(y)
    F,V = sol.sol(y)
    assert np.all(V < 0)
    I = sum(base.energies(y,(F,V)))
    ell = alpha*I*hc/(2*me)
    # Composite Simpson weights in log radius.
    weight = np.ones(n+1)
    weight[1:-1:2] = 4
    weight[2:-1:2] = 2
    weight *= (y[1]-y[0])/3*base.qp(F)*V
    charge = weight.sum()
    assert abs(charge-1) < 1e-8
    weight /= charge
    r = ell*x
    rms = np.sqrt(weight@(r*r))
    prior = load(161,'radial')[-1]
    assert abs(rms/ell/prior['rms']-1) < 1e-5
    assert abs(I/prior['I']-1) < 1e-7

    def form(q):
        return weight@np.sinc(q*r/(hc*np.pi))

    # Independent quadrature in ordinary radius, same profile.
    z = np.linspace(inner,outer,80001)
    f,v = sol.sol(np.log(z))
    rho = base.qp(f)*v/z
    norm = simpson(rho,x=z)
    def linear(q):
        return simpson(rho*np.sinc(q*z*ell/(np.pi*hc)),x=z)/norm

    def inferred(q):
        return 6*(1-form(q))*(hc/q)**2
    inferred_r = np.sqrt((4*inferred(.25)-inferred(.5))/3)
    assert abs(inferred_r/rms-1) < 1e-5
    return (form,linear,r,weight,[inner,outer,I,ell,charge,norm,rms,inferred_r])


def hydrogen(r,weight):
    # Shell minus point potential is +alpha hc (1/s - 1/r) inside r.
    # Integrate the exact nonrelativistic 2S minus 2P probability difference.
    nodes,weights = np.polynomial.legendre.leggauss(16)
    integral = np.zeros_like(r)
    for u,b in zip((nodes+1)/2,weights/2):
        x = u*r/bohr
        integral += b*u*(1-u)*np.exp(-x)*((2-x)**2/8-x*x/24)
    direct = alpha*hc*MHz_per_MeV/bohr**3*(weight@(r*r*integral))
    coefficient = alpha*hc*MHz_per_MeV/(12*bohr**3)
    r2 = weight@(r*r)
    contact = coefficient*r2
    assert abs(direct/contact-1) < .001
    return [bohr,coefficient,contact,direct,rp_H,dr_H,rp_mu,
            np.sqrt(rp_mu**2+r2),rp_H**2-r2,coefficient*rp_H**2,
            coefficient*(rp_mu**2+r2-rp_H**2)]


def excitations(out,ell):
    rows = []
    for label,record in [('radial',load(168,'roots')[0]),('E2',load(177,'adaptive')[0])]:
        omega,gamma = record['omega'],record['gamma']
        rows.append([label,omega,gamma,omega*hc/ell,gamma*hc/ell,omega*hc/(ell*me)])
    base.save(out,'poles','channel omega gamma energy_MeV damping_MeV energy_over_rest',rows)
    scan = load(177,'scan28')
    k = scan['k']
    p1,p3 = scan['orbital1_to_E2'],scan['orbital3_to_E2']
    total = p1+p3
    assert total.max() < 1+1e-7
    peak = np.argmax(scan['delay'])
    assert abs(k[peak]-rows[-1][1]) < .01
    base.save(out,'conversion','k equivalent_MeV E2_to_1 E2_to_3 combined delay',
              zip(k,k*hc/ell,p1,p3,total,scan['delay']))
    print('delay peak',k[peak], total[peak], 'conversion peak',k[total.argmax()],total.max())


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    coarse = profile(5e-5,80,1e-8,20000)
    fine = profile(1e-5,160,1e-9,40000)
    form,linear,r,weight,summary = fine
    base.save(out,'profile_checks','inner outer I ell_fm charge_log charge_linear rms_fm slope_fm',
              [coarse[-1],summary])
    probes = np.unique(np.r_[0,.01,.1,.25,.5,me,1.,2.,5.,np.arange(10,501,10)])
    checks = [[q,form(q),coarse[0](q),linear(q)] for q in probes]
    err = max(max(abs(b-a),abs(c-a)) for _,a,b,c in checks)
    assert err < 1e-6 and abs(form(0)-1)<1e-12
    base.save(out,'quadrature','q_MeV fine coarse linear',checks)
    grid = np.unique(np.r_[probes,np.arange(0,500.01,.5)])
    curve = np.array([form(q) for q in grid])
    base.save(out,'electric','q_MeV F intensity loss',zip(grid,curve,curve**2,1-curve**2))
    thresholds = []
    for loss in (.01,.1,.5):
        i = np.flatnonzero(curve**2 <= 1-loss)[0]
        q = brentq(lambda p:form(p)**2-1+loss,grid[i-1],grid[i])
        thresholds.append([loss,q,q/me,form(q)])
    base.save(out,'thresholds','loss q_MeV q_over_mass F',thresholds)
    atomic = hydrogen(r,weight)
    base.save(out,'hydrogen','bohr_fm MHz_per_fm2 contact_MHz direct_MHz H_fm H_error_fm muH_fm apparent_fm required_proton_fm2 H_size_MHz excess_MHz',[atomic])
    print('profile',summary,'quadrature',err,'thresholds',thresholds,'atomic',atomic)
    excitations(out,summary[3])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
