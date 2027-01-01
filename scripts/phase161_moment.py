"""Dimensionless classical weak rotation response. No electron data."""
import importlib
from pathlib import Path
import sys
from scipy.integrate import cumulative_simpson, simpson, solve_bvp
import numpy as np

model = importlib.import_module('phase161')


def compute(left,right,tol):
    z = np.linspace(np.log(left),np.log(right),501)
    sol = solve_bvp(model.rhs,model.boundary,z,model.trial(np.exp(z)/.45),
                    tol=tol,max_nodes=50000)
    if not sol.success:
        raise RuntimeError(sol.message)
    y = np.linspace(z[0],z[-1],40001)
    x = np.exp(y)
    F,V = sol.sol(y)
    dq = model.qp(F)*V
    I = sum(model.energies(y,(F,V)))
    H = cumulative_simpson(x*x*dq,x=y,initial=0)
    r2 = H[-1]+right**2*F[-1]**3/np.pi
    D = 2*simpson(dq*H/x,x=y)
    D2 = 3*simpson(H*H/x**3,x=y)+H[-1]**2/right**3
    K = simpson(x**3*np.sin(F)**2,x=y)+right**3*F[-1]**2
    if abs(D/D2-1)>1e-7:
        raise ValueError((D,D2))
    return [right,I,r2,K,D,D2,I*r2/(2*K),I*r2/(2*(K+D/3)),I*np.sqrt(r2)/2]


if __name__=='__main__':
    rows = [compute(1e-4,40,1e-6),compute(5e-5,80,1e-8)]
    print(rows)
    if abs(rows[0][-2]/rows[1][-2]-1)>.001:
        raise ValueError('rotation convergence')
    model.save(Path(sys.argv[1]),'moment','outer I rms2 K D D_parts g_scalar_only g_rot M_Rrms_over_alpha',rows)
