"""Two guided centres and two source hypotheses. No field backreaction."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from phase188 import load, base, alpha, hc, me


def guidance(out):
    # Units hbar=m=1. Columns are normal axes of the initial packet.
    O = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    rows = []
    for widths in (np.array([2.,1.]),np.ones(2)):
        tau = 2*widths**2
        def velocity(t):
            return (O*(t/(tau**2+t*t)))@O.T
        def ode(t,y):
            return (velocity(t)@y.reshape(2,2)).ravel()
        times = [0.,1.,2.,4.,8.]
        flow = solve_ivp(ode,[0,8],np.eye(2).ravel(),t_eval=times,
                         method='DOP853',rtol=1e-12,atol=1e-14)
        assert flow.success
        initial = (O*widths**2)@O.T
        for t,y in zip(times,flow.y.T):
            M = y.reshape(2,2)
            dilation = np.hypot(1,t/tau)
            expected = (O*(widths*dilation)**2)@O.T
            transport = np.linalg.norm(M@initial@M.T-expected)/np.linalg.norm(expected)
            err = np.linalg.norm(M-(O*dilation)@O.T)
            # Independent phase gradient of exp[-u^2/(4 sigma^2 (1+i t/tau))].
            grad = np.imag(-1/(2*widths**2*(1+1j*t/tau)))
            assert np.max(abs((O*grad)@O.T-velocity(t))) < 1e-12
            cross = velocity(t)[0,1]
            assert max(err,transport) < 1e-8
            if t > 0:
                assert (abs(cross)>1e-8) == (widths[0]!=widths[1])
            rows.append([*widths,t,cross,err,transport])
    base.save(out,'guidance','sigma_plus sigma_minus t dv1_dx2 flow_error density_covariance_error',rows)


def sources(out):
    table = load(188,'electric')
    rows = []
    for centre in (0.,5.,50.):
        q = table['q_MeV']
        phase = np.exp(1j*q*centre/hc)
        for label,intrinsic in [('winding',table['F']),('point',np.ones_like(q))]:
            ratio = abs(phase*intrinsic)**2
            err = np.max(abs(ratio-intrinsic**2))
            assert err < 1e-12
            rows.append([label,centre,err,ratio[q==10][0],ratio[q==100][0]])
    base.save(out,'translation','source centre_fm max_difference ratio10 ratio100',rows)
    # Fixed UV shell independent of winding size. Original gradient energy
    # at unit size is half the calibrated rest energy by the virial relation.
    rows = []
    for cutoff in (1.,.1,.01,.001):
        field = alpha*hc/(2*cutoff)
        for scale in (.25,.5,1.,2.):
            grad = me*scale/2
            rows.append([cutoff,scale,field,grad+field,grad+me/(2*scale)])
    base.save(out,'energy','cutoff_fm scale shell_MeV replaced_MeV original_MeV',rows)


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    guidance(out)
    sources(out)
