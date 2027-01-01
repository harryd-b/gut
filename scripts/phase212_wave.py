"""Free axial j=3 pulse about the degree-one sphere. No driving source."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from phase212 import K
from phase176 import potentials
from phase168 import profile, base


def pulse(sol,h,wall):
    x = np.arange(1,round(wall/h))*h
    fv = sol.sol(np.log(x))
    delta,b = potentials(x,fv)
    m = 12/x**2
    # u = x sin(F) times the infinitesimal angular flow time.
    Y = np.zeros((4,len(x)))
    Y[0] = x*np.sin(fv[0])**3
    dt = h/2
    def rhs(Y):
        u,v,p,q = Y
        lap = -2*Y[:2]
        lap[:,1:] += Y[:2,:-1]
        lap[:,:-1] += Y[:2,1:]
        lap /= h*h
        return np.array([p,q,lap[0]-(m+delta)*u-b*q,lap[1]-m*v+b*p])

    def energies(Y):
        u,v,p,q = Y
        local = np.array([p*p+(m+delta)*u*u,q*q+m*v*v])
        edges = (np.diff(Y[:2],axis=1,prepend=0.,append=0.)/h)**2
        cut = round(2/h)
        inside = local[:,:cut-1].sum(axis=1)+.5*local[:,cut-1]+edges[:,:cut].sum(axis=1)
        return .5*h*inside,.5*h*(local.sum(axis=1)+edges.sum(axis=1))

    E0 = energies(Y)[1].sum()
    rows = []
    for i in range(round(8/dt)+1):
        if i%round(.25/dt)==0:
            inside,total = energies(Y)
            rows.append([h,wall,i*dt,E0,inside.sum()/E0,inside[0]/E0,inside[1]/E0,
                         total[1]/E0,total.sum()/E0-1])
        if i==round(8/dt):
            break
        k1 = rhs(Y)
        k2 = rhs(Y+dt*k1/2)
        k3 = rhs(Y+dt*k2/2)
        k4 = rhs(Y+dt*k3)
        Y += dt*(k1+2*k2+2*k3+k4)/6
    return np.array(rows)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    runs = [pulse(sol,h,w) for h,w in [(.01,14),(.005,14),(.0025,14),(.005,18)]]
    y = np.linspace(-12,10,12001)
    F,V = sol.sol(y)
    S = np.sin(F)**2
    # Independent second-order energy from the static angular strain.
    static = K*simpson(np.exp(y)*S*((np.sin(2*F)*V)**2+10*S**2),x=y)/2
    print('static vs pulse',static,K*runs[2][0,3])
    assert abs(K*runs[2][0,3]/static-1)<.0001
    base.save(out,'pulse','h wall time E0 retained sigma_inside EM_inside EM_total drift',np.vstack(runs))
    for a,b in [(0,1),(1,2),(1,3)]:
        print(a,b,np.max(abs(runs[a][:,4:8]-runs[b][:,4:8]),axis=0))
    print('max drift',np.max(abs(np.vstack(runs)[:,-1])))
    assert np.max(abs(np.vstack(runs)[:,-1]))<.001
    assert np.max(abs(runs[1][:,4:8]-runs[2][:,4:8]))<.001
    assert np.max(abs(runs[1][:,4:8]-runs[3][:,4:8]))<.001


if __name__ == '__main__':
    run(Path(sys.argv[1]))
