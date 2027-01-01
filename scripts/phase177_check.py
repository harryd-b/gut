"""Static energy pivots and an adaptive frequency check."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import root
from phase168_pole import solve
from phase177 import generator, profile, base, basis, outgoing, wr


def static(sol,R,h):
    # Piecewise linear fields, midpoint potential and gradient connection.
    x = (np.arange(round(R/h))+.5)*h
    a = generator(x,sol.sol(np.log(x)))
    W = a[:,3:,:3]
    B = -a[:,:3,:3]
    left,right = B/2-np.eye(3)/h,B/2+np.eye(3)/h
    def block(l,r):
        return h*(l.transpose(0,2,1)@r+W/4)
    diag = block(right,right)[:-1]+block(left,left)[1:]
    off = block(left,right)[1:-1]
    minimum = np.inf
    for i,d in enumerate(diag):
        if i:
            d = d-off[i-1].T@np.linalg.solve(prev,off[i-1])
        minimum = min(minimum,np.linalg.eigvalsh(d)[0])
        prev = d
    assert minimum>0
    return minimum


def adaptive(sol):
    # Evolve the full first-order matrix from a smaller inner sphere
    # and an independent exterior ray. No fixed RK4 mesh.
    start,R,length,d = .0015,1.6,18,np.exp(.87j)
    b = basis(-1)
    init = np.vstack((b,b*np.array([2,4,3])/start))*start**np.array([2,4,3])
    def bg(t,p):
        x = R+d*t
        f,v = p
        return d/x*np.array([v,np.sin(2*f)+base.qp(f)*base.charge(f)/x**2-v])
    field = solve(bg,(0,length),sol.sol(np.log(R)),2e-12,True)
    def fun(pair):
        k = complex(*pair)
        def rhs(x,fv,y):
            a = generator(np.array([x]),fv)[0].astype(complex)
            a[3:,:3] -= k*k*np.eye(3)
            return (a@y.reshape(6,3)).ravel()
        def inner(t,y):
            x = np.exp(t)
            return x*rhs(x,sol.sol(t),y)
        def outer(t,y):
            return d*rhs(R+d*t,field(t),y)
        u = solve(inner,np.log([start,R]),init.ravel(),1e-11)
        end = R+d*length
        # Rescale all outgoing columns by a constant for absolute tolerance.
        g0 = outgoing(np.array([k]),end).ravel()*np.exp(-1j*k*end)
        g = solve(outer,(length,0),g0,1e-11)*np.exp(1j*k*end)
        det = np.linalg.det(wr(g.reshape(1,6,3),u.reshape(1,6,3))[0])
        return [det.real,det.imag]
    ans = root(fun,[3.177,-.367],tol=1e-9)
    assert np.linalg.norm(ans.fun)<1e-7
    return ans.x


def run(out):
    sol = profile()
    pivots = [[R,h,static(sol,R,h)] for R,h in [(16,.01),(32,.005),(64,.0025)]]
    print(pivots,flush=True)
    omega,neg = adaptive(sol)
    cycles = -omega/(2*np.pi*neg)
    print(omega,-neg,cycles,np.exp(-1/cycles),flush=True)
    poles = np.loadtxt(out/'poles.csv',delimiter=',',skiprows=1)
    assert np.all(poles[:,6]==0) and np.all(poles[:,[9,13]]==1)
    assert np.max(abs(poles[:,-4: -2]-[omega,-neg])) < 2e-5
    base.save(out,'static','radius step min_pivot',pivots)
    base.save(out,'adaptive','omega gamma cycles retention',[[omega,-neg,cycles,np.exp(-1/cycles)]])


if __name__=='__main__':
    run(Path(sys.argv[1]))
