"""Electric and magnetic tests in the Phase 195 dilation family."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.integrate import solve_bvp, quad
from scipy.interpolate import CubicSpline
import phase161 as field
from phase195 import alpha, spectrum, root
from phase195_check import compton, g_e

atom = np.genfromtxt(root/'phase188/hydrogen.csv',names=True,delimiter=',')

def hydrogen(x, y, w, E, s, p, count):
    # Average shell shift over charge, then over ground-state size.
    scale = E*compton
    sizes = np.linspace(0,80,count)
    def kernel(a):
        r = scale*a*x
        return simpson(w*r*r*np.exp(-r/atom['bohr_fm']),x=y)
    shift = p@CubicSpline(sizes,[kernel(a) for a in sizes])(s)
    return shift*atom['MHz_per_fm2']

def calculate(right, n):
    left = .004/right
    grid = np.linspace(np.log(left), np.log(right), 501)
    sol = solve_bvp(field.rhs,field.boundary,grid,field.trial(np.exp(grid)/.45),
                    tol=1e-8,max_nodes=50000)
    assert sol.success
    y = np.linspace(grid[0],grid[-1],n+1)
    x = np.exp(y)
    F,V = sol.sol(y)
    def integral(z):
        return simpson(z,x=y)
    I2,IC = field.energies(y,(F,V))
    K = integral(x**3*np.sin(F)**2)+right**3*F[-1]**2
    H = integral(x**3*V**2)+4*right**3*F[-1]**2
    dq = field.qp(F)*V
    tail = right**2*F[-1]**3/np.pi
    r2 = integral(x*x*dq)+tail
    lam = -r2/(integral(x*x*dq*np.cos(F))+tail)
    states, factors = [], []
    # Tabulate unit-scale transforms, then average over the ground state.
    t = np.linspace(0,125,501 if right==40 else 1001)
    transforms = [CubicSpline(t,[integral(w*np.sinc(k*x/np.pi)) for k in t])
                  for w in (dq,dq*np.cos(F))]
    for name,l in [('original',0.),('positive_limit',-1.),('cancel',lam)]:
        w = dq*(1+l*np.cos(F))
        q = field.charge(F)-2*l*np.sin(F)**3/(3*np.pi)
        moment = integral(x*x*w)+(1+l)*tail
        h = cumulative_simpson(x*x*w,x=y,initial=0)
        D = 2*integral(w*h/x)
        C = integral(q*q/x)+1/right
        assert abs(D-3*integral(h*h/x**3)-h[-1]**2/right**3)<1e-7
        assert abs(integral(w)-1)<1e-8 and D>0
        if not l:
            assert abs(C-IC)<1e-9
        if name=='cancel':
            assert abs(moment)<1e-12 and l < -1
            moment = 0.
        curves = []
        cells = 6000 if right==40 else 12000
        P = I2,C,moment,K,D,H,0
        row = spectrum(P,.5,1,cells,80,curves=curves)[0]
        E,mean,R,MR,g = row[6:11]
        s,p = np.array(curves).T[2:4]
        p = p*80**1.5/cells/(1.5*np.sqrt(s))
        assert abs(p.sum()-1)<1e-10
        assert abs(E*np.sqrt(moment*(p@s**2))-MR)<1e-10
        shift = hydrogen(x,y,w,E,s,p,201 if right==40 else 401)
        states.append([right,name,l,integral(w),-integral(np.minimum(w,0)),
                       moment,C,D,E,mean,MR,g,shift,shift/atom['H_size_MHz']])
        for k in [0,.01,.05,.1,.25,.5,1,2,5]:
            z = k*E*s
            assert z.max()<=t[-1]
            G = p@(transforms[0](z)+l*transforms[1](z))
            factors.append([right,name,k,G,1-k*k*MR**2/6])
    return states,factors

def run(out):
    out.mkdir(exist_ok=True,parents=True)
    for z in [.0001,.01,.1,1,5]:
        value = quad(lambda t:t*(1-t)*(4-4*z*t+2*(z*t)**2/3)*np.exp(-z*t)/8,0,1)[0]
        assert abs(value-np.exp(-z)/12)<1e-14
    a,b = calculate(40,20000)
    c,d = calculate(80,40000)
    for u,v in [(a,c),(b,d)]:
        np.testing.assert_allclose(np.array([r[2:] for r in u]),
                                   np.array([r[2:] for r in v]),rtol=1e-5,atol=2e-6)
    np.testing.assert_allclose(c[0][10:12],[3.3449937,1.45550027],rtol=1e-5)
    field.save(out,'currents','outer case lambda Q negative_charge r2 IC D E mean_s MR g shift_MHz budget_ratio',a+c)
    mr = atom['H_fm']/compton
    limit = 2*mr/(3*np.sqrt(.75))
    field.save(out,'rotation','MR_budget g_at_unit_speed required_speed',[[mr,limit,g_e/limit]])
    field.save(out,'electric','outer case momentum_over_mass G slope_only',b+d)
    rows = []
    for eps in [0,.01,.1]:
        k = np.pi/(alpha*(1-eps)**2)
        rows.append([eps,k,k*.51099895])
    field.save(out,'band','tolerance max_band_over_mass max_band_MeV',rows)
    print(c)

if __name__=='__main__':
    run(Path(sys.argv[1]))
