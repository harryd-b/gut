"""Release the dilation in the Phase 168 radial wave equation."""
from pathlib import Path
import sys
import numpy as np
import phase168
from phase198 import coefficients, model


def release(sol,h,right,period):
    dt = .4*h
    steps = int(np.ceil(5*period/dt))
    assert 2+(steps+1)*h < right-5
    x = np.arange(1,round(right/h))*h
    V = phase168.potential(sol,x,False)
    # psi = x dF(x/s)/ds at s=1, taper only outside causal domain.
    initial = -x*sol.sol(np.log(x))[1]
    initial *= np.cos(.5*np.pi*np.clip((x-right+5)/5,0,1))**2
    core = round(2/h)
    weights = initial[:core].copy()
    weights[-1] *= .5
    weights /= weights@initial[:core]
    # Taylor start at zero velocity, then leapfrog.
    def acceleration(u):
        return .16*(u[2:]-2*u[1:-1]+u[:-2])-dt*dt*V*u[1:-1]
    prev = np.pad(initial,1)
    u = prev.copy()
    u[1:-1] += .5*acceleration(prev)
    trace = [1.]
    for _ in range(steps):
        trace.append(weights@u[1:core+1])
        prev[1:-1] = 2*u[1:-1]-prev[1:-1]+acceleration(u)
        prev,u = u,prev
    t = dt*np.arange(steps+1)/period
    y = np.array(trace)
    return np.array([max(abs(y[(t>=i)&(t<i+1)])) for i in range(5)]),t,y


def run(out):
    sol = phase168.profile()
    *_,B,C = coefficients(80,24000)
    period = 2*np.pi*np.sqrt(B/C)
    rows = []
    for h,right in [(.01,56),(.005,56),(.005,64)]:
        peaks,t,y = release(sol,h,right,period)
        rows.append([h,right,period,*peaks])
    np.testing.assert_allclose(rows[0][3:],rows[1][3:],rtol=.01,atol=1e-6)
    np.testing.assert_array_equal(rows[1][3:],rows[2][3:])
    print(rows[-1])
    model.save(out,'release','h outer period peak1 peak2 peak3 peak4 peak5',rows)
    model.save(out,'trace','periods projection',zip(t[::8],y[::8]))


if __name__=='__main__':
    run(Path(sys.argv[1]))
