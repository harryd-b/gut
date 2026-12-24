"""Reconstruct moving spherical initial data using geometry and its time jet."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
from phase169 import base, static


def ratio(y,speed):
    # Smooth at the centre for a regular velocity of F. Peak at x=0.5.
    u = 2*np.exp(y)
    return speed*2*u/(1+u*u)


def snapshot(sol,k,y,speed):
    def rhs(z,state):
        F,V = sol.sol(z)[:2]
        T = ratio(z,speed)*V
        U = 2*np.sin(F)**2+base.charge(F)**2*np.exp(-2*z)
        return [k*((1-state[0])*(V*V+T*T)+U)-state[0], k*(V*V+T*T)]
    metric = solve_ivp(rhs,(y[0],y[-1]),[k*sol.sol(y[0])[1]**2,0.],
                       t_eval=y,rtol=1e-11,atol=1e-15,method='DOP853')
    assert metric.success
    C,a = metric.y
    a = a-a[-1]
    N = 1-C
    assert min(N)>0
    F,V = sol.sol(y)[:2]
    T = ratio(y,speed)*V
    Ft = np.exp(a-y)*N*T
    Ct = 2*k*N*V*Ft
    return (C,a,Ct),(F,V,T,Ft)


def extract(y,C,a,Ct):
    N = 1-C
    B = np.exp(a)*N
    norm = np.gradient(a,y,edge_order=2)
    cross = np.exp(y)*Ct/(N*B)
    assert min(norm-abs(cross))>-1e-5
    plus,minus = [-np.sqrt(np.maximum(norm+s*cross,0)) for s in (1,-1)]
    v,t = (plus+minus)/2,(plus-minus)/2
    arc = -v[0]-cumulative_simpson(v,x=y,initial=0)
    root = (arc[-1]-v[-1]/2)/np.pi
    return np.pi-arc/root,v/root,t/root,B*t*np.exp(-y)/root,root**2


def run(out):
    rows = []
    for k in [.01,.1]:
        sol = static(k,fine=True)
        for n in [8001,16001]:
            y = np.linspace(-9,7,n)
            core = (y>-3)&(y<1)
            for speed in [-.6,0.,.6,1.4]:
                geom,truth = snapshot(sol,k,y,speed)
                rec = extract(y,*geom)
                if speed==-.6:
                    reverse = geom
                if speed==.6:
                    np.testing.assert_array_equal(reverse[:2],geom[:2])
                    np.testing.assert_array_equal(reverse[2],-geom[2])
                errors = [max(abs(a[core]-b[core])) for a,b in zip(truth,rec)]
                rows.append([k,n,speed,rec[-1],*errors,max(abs(geom[2]))])
                if abs(speed)<1:
                    assert max(*errors,abs(rec[-1]/k-1))<.001
                else:
                    assert max(errors)>.01
    base.save(out,'motion','kappa samples amplitude inferred_kappa F_error V_error T_error Ft_error max_Ct',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
