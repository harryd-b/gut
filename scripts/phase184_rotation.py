"""Leading slow internal rotation matched to the outgoing massless dipole."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.special import spherical_jn, spherical_yn
from phase168 import profile,base


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    y = np.linspace(-12,10,40001)
    x = np.exp(y)
    F,V = sol.sol(y)
    dq = base.qp(F)*V
    degree = simpson(dq,x=y)
    assert abs(degree-1)<1e-10
    K = simpson(x**3*np.sin(F)**2,x=y)+x[-1]**3*F[-1]**2
    H = cumulative_simpson(dq*x**2,x=y,initial=0)
    inertia = K+2*simpson(dq*H/x,x=y)/3
    assert abs(inertia-.271274419)<1e-7
    r = np.array([10.,30.,100.,300.,1000.,3000.])
    f,v = sol.sol(np.log(r))
    tail = r*r*np.sin(f)
    C = tail[-1]
    assert abs(tail[-2]/C-1)<1e-5
    print('degree inertia C power coefficient time coefficient',degree,inertia,C,C*C,inertia/(2*C*C))
    base.save(out,'tail','radius coefficient log_slope',np.c_[r,tail,v/np.tan(f)])
    rows = []
    for w in [1e-2,1e-3,1e-4,1e-5,1e-6]:
        m = 1/np.sqrt(w)
        f,v = sol.sol(np.log(m))
        z0 = w*m
        # Fix complex exterior normalization by matching the core value.
        def hankel(z,d=False):
            return spherical_jn(1,z,d)+1j*spherical_yn(1,z,d)
        factor = np.sin(f)/hankel(z0)
        slope = z0*hankel(z0,True)/hankel(z0)
        mismatch = abs(slope-v/np.tan(f))
        z = np.array([.25,1.,4.,16.])
        u,ux = factor*hankel(z),factor*w*hankel(z,True)
        power = (z/w)**2*w*np.imag(u.conj()*ux)
        assert max(abs(power/power[0]-1))<1e-11
        analytic = C*np.exp(1j*z)*(1-1j*z)/(z/w)**2
        np.testing.assert_allclose(analytic,1j*C*w*w*hankel(z),rtol=1e-11,atol=0)
        energy = inertia*w*w/2
        rows.append([w,m,mismatch,*power,power[0]/w**4,energy,energy/power[0]])
        print(*rows[-1])
    assert abs(rows[-1][7]/C**2-1)<1e-5
    base.save(out,'rotation','omega match slope_error flux025 flux1 flux4 flux16 scaled_power stored initial_energy_time',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
