"""Constrained instantaneous magnetic response of the axial twist."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from scipy.linalg import solveh_banded
import phase161 as model

root = Path(__file__).resolve().parents[1]/'data'


def grid(right, cells):
    knots = np.linspace(np.log(.004/right), np.log(right), 501)
    sol = solve_bvp(model.rhs, model.boundary, knots,
                    model.trial(np.exp(knots)/.45), tol=1e-8, max_nodes=50000)
    assert sol.success
    h = (knots[-1]-knots[0])/cells
    x = np.exp(knots[0]+h*(np.arange(cells)+.5))
    F, V = sol.sol(np.log(x))
    # Midpoint quadrature. Assign the asymptotic sigma inertia to the last cell.
    weight = h*x**3*np.sin(F)**2
    weight[-1] += right**3*sol.sol(knots[-1])[0]**2
    return x, F, V, weight, h


def test(mesh, scale, lam, D, reference):
    x, F, V, weight, h = mesh
    dq = model.qp(F)*V*h*(1+lam*np.cos(F))
    W = weight*scale**3
    m = (scale*x)**2*dq
    # Green function = sqrt(x_i x_j)/3 times rho^|i-j|.
    # The latter matrix has a tridiagonal inverse.
    rho = np.exp(-1.5*h)
    P = np.zeros((2,len(x)))
    P[0] = 1+rho**2
    P[0,[0,-1]] = 1
    P[1,:-1] = -rho
    P /= 1-rho**2
    L = np.sqrt(scale*x/3)*dq

    def apply(v):
        # Independent integration of the two pieces of the Green function.
        d = dq*v
        inner = np.cumsum(x*x*d)/x
        outer = x*x*(np.cumsum((d/x)[::-1])[::-1]-d/x)
        return W*v+scale*dq*(inner+outer)/3

    # Woodbury inversion of A = diag(W) + diag(L) P^-1 diag(L).
    P[0] += L*L/W
    z = (m-L*solveh_banded(P,L*m/W,lower=True))/W
    err = np.linalg.norm(apply(z)-m)/np.linalg.norm(m)
    assert err < 1e-8
    one = np.ones_like(x)
    inertia = apply(one).sum()
    assert abs((inertia-W.sum())/(scale*D/3)-1)<1e-4
    assert abs(dq.sum()-1)<1e-7
    # Baseline has unit angular speed. All ratios survive scaling to zero speed.
    rigid = m.sum()
    if lam:
        assert abs(rigid/scale**2)<1e-7
    response = z-rigid/inertia
    chi = m@response
    assert chi>0
    if reference is None:
        reference = rigid/inertia
    delta = reference*inertia
    extra = response*(delta/chi)
    v = one+extra
    Av = apply(v)
    cost = v@Av/inertia-1
    assert abs(Av.sum()/inertia-1)<1e-9
    assert abs((m@v-rigid)/delta-1)<1e-9
    assert abs(cost-delta**2/(chi*inertia))<1e-8
    # Additional perturbation projected off both constraints must cost energy.
    probe = np.exp(-x*x)
    probe -= apply(probe).sum()/inertia
    probe -= response*((m@probe)/chi)
    assert abs(m@probe)<1e-8 and abs(apply(probe).sum())<1e-8
    assert (v+probe)@apply(v+probe)>v@Av
    grad = scale*np.sum(np.sqrt(x[:-1]*x[1:])*np.sin((F[1:]+F[:-1])/2)**2
                        *np.diff(v)**2)/h
    assert grad>0
    return [inertia,rigid/inertia,chi,cost,grad/inertia,err], v


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    src = np.genfromtxt(root/'phase196/currents.csv',names=True,delimiter=',',
                        dtype=None,encoding='utf8')
    rows, samples = [], []
    for right,n in [(40,6000),(80,12000),(80,24000)]:
        mesh = grid(right,n)
        for scale, case in [(1,'original'),(26,'original'),(26,'cancel')]:
            rec = src[(src['outer']==80)&(src['case']==case)].item()
            lam, D = rec[2], rec[7]
            values,v = test(mesh,scale,lam,D,None if case=='original' else rows[-1][5])
            rows.append([right,n,scale,case,*values])
            if n==24000:
                for r in [.01,.05,.1,.2,.4,.8,1.6,3.2,6.4]:
                    samples.append([scale,case,r,np.interp(r,mesh[0],v)])
    for a,b in zip(rows[:-3],rows[3:]):
        np.testing.assert_allclose(a[4:-1],b[4:-1],rtol=.001,atol=1e-7)
    model.save(out,'response','outer cells scale case inertia rigid_ratio chi extra_fraction gradient_ratio residual',rows)
    model.save(out,'speeds','scale case x relative_angular_speed',samples)
    for row in rows[-3:]:
        print(row)


if __name__=='__main__':
    run(Path(sys.argv[1]))
