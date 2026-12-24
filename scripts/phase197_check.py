"""Cartesian pullback test and dense constrained weak-field check."""
import sys
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
from phase197 import grid, model, root

axis = np.array([2.,-1.,3.])/np.sqrt(14.)


def cartesian():
    y = np.linspace(np.log(5e-5),np.log(80),501)
    sol = model.solve_bvp(model.rhs,model.boundary,y,model.trial(np.exp(y)/.45),
                          tol=1e-8,max_nodes=50000)
    assert sol.success
    rows = []
    rng = np.random.default_rng(197)
    directions = rng.standard_normal((32,3))
    directions /= np.linalg.norm(directions,axis=1)[:,None]
    for label,spin,rate in [('frozen',0.,0.),('rotation',1.,0.),('mixed',1.,.13)]:
        def field(z):
            t, p = z[0],z[1:]
            r = np.linalg.norm(p)
            x = r*np.exp(-rate*t)
            F = sol.sol(np.log(x))[0]
            angle = .4*np.sin(x)+spin*t/(1+x*x)
            n = Rotation.from_rotvec(-axis*angle).apply(p/r)
            return np.r_[np.cos(F),np.sin(F)*n]
        for step in [1e-3,1e-4]:
            errors = []
            for r,n in zip(np.geomspace(.05,3,len(directions)),directions):
                z = np.r_[0.,r*n]
                U = field(z)
                h = step*min(r,1)
                deriv = np.array([(field(z+e)-field(z-e))/(2*h) for e in h*np.eye(4)])
                # Alternating cofactors of the spacetime derivatives.
                j = np.array([(-1)**(i+1)*np.linalg.det(np.vstack(
                    [U,np.delete(deriv,i,axis=0)])) for i in range(4)])/(2*np.pi**2)
                F,V = sol.sol(np.log(r))
                density = model.qp(F)*V/(4*np.pi*r**3)
                vel = rate*z[1:]+spin*np.cross(axis,z[1:])/(1+r*r)
                errors.append(abs(j/density-np.r_[1.,vel]))
            err = np.max(errors,axis=0)
            rows.append([label,step,err[0],max(err[1:])])
            if step==1e-4:
                assert max(err)<2e-7
    return rows


def probe():
    src = np.genfromtxt(root/'phase196/currents.csv',names=True,dtype=None,
                        encoding='utf8',delimiter=',')
    x,F,V,W,h = grid(80,400)
    s = 26
    kernel = np.minimum.outer(x,x)**2/(3*np.maximum.outer(x,x))
    rows = []
    for case in ['original','cancel']:
        lam = src['lambda'][(src['outer']==80)&(src['case']==case)].item()
        dq = model.qp(F)*V*h*(1+lam*np.cos(F))
        A = np.diag(W*s**3)+s*np.outer(dq,dq)*kernel
        m = (s*x)**2*dq
        I = A.sum()
        # In mass-normalized canonical coordinates y=L^-1 p with A=L L^T,
        # minimize |y-b L^-1 m|^2/2 at fixed total momentum I.
        L = np.linalg.cholesky(A)
        a = L.T@np.ones(len(x))
        d = np.linalg.solve(L,m)
        def energy(b):
            y = b*d + a*((I-b*(a@d))/(a@a))
            assert abs(a@y-I)<1e-9
            omega = np.linalg.solve(L.T,y-b*d)
            assert np.ptp(omega)<1e-8
            return .5*np.linalg.norm(y-b*d)**2
        for b in [.1,.01]:
            slope = (energy(-b)-energy(b))/(2*b*I)
            assert abs(slope-m.sum()/I)<1e-10
            rows.append([case,b,slope,m.sum()/I])
    return rows


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    model.save(out,'cartesian','case step density_error velocity_error',cartesian())
    model.save(out,'probe','case field moment_per_spin rigid_ratio',probe())
