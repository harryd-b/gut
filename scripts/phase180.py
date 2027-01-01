"""Finite-volume reconstruction of the four electric poles at kappa=.30."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import root
from phase179 import static, system, basis, orders, outgoing, solve, rhs, base

J = 8
K = .30


def equations(nodes,x,state,factor):
    a,q = system(x,state,K,J)
    ab = CubicSpline(nodes,np.column_stack([a.reshape(-1,36)*factor[:,None],q*q*factor]))
    def integrate(k,left,right,Y,dense=False):
        def fun(t,y):
            row = ab(t)
            u = y.reshape(6,3)
            r = row[:-1].reshape(6,6)@u
            r[3:] -= k*k*row[-1]*u[:3]
            return r.ravel()
        return solve(fun,(left,right),Y.ravel(),2e-11,dense)
    return integrate


def prepare(sol,fine):
    start,R,end,theta,length,n = ((.004,.79,10.,.96,7.,12001) if fine
                                else (.008,.86,9.,.82,6.,6001))
    y = np.linspace(np.log(start),np.log(end),n)
    real = equations(y,np.exp(y),sol.sol(y),np.ones(n))
    d = np.exp(1j*theta)
    field = solve(lambda t,u:d*rhs(end+d*t,u,K)/(end+d*t),(0,length),
                  sol.sol(np.log(end)),1e-12,True)
    t = np.linspace(0,length,1201)
    z = end+d*t
    ray = equations(t,z,field(t),d/z)
    b = basis(J,-1)
    init = np.vstack([b,b*(orders(J)+1)])*start**(orders(J)+1)
    def match(k,dense=False):
        g = outgoing(J,np.array([k]),z[-1])[0]
        g[3:] *= z[-1]
        g = ray(k,length,0,g)*np.exp(1j*k*d*length)
        u = real(k,np.log(start),np.log(R),init,dense)
        v = real(k,np.log(end),np.log(R),g,dense)
        if dense:
            return u,v
        return np.column_stack([u.reshape(6,3),-v.reshape(6,3)])
    return match,start,R


def reconstruct(sol,seed,setup,fine,diagnostic=None):
    match,start,R = setup
    ref = np.linalg.norm(match(seed),axis=0)
    def fun(pair):
        val = np.linalg.det(match(complex(*pair))/ref)
        return val.real,val.imag
    ans = root(fun,[seed.real,seed.imag],tol=1e-11)
    k = complex(*ans.x)
    u,v = match(k,True)
    def fields(y):
        return np.column_stack([u(y).reshape(6,3),-v(y).reshape(6,3)])
    A = fields(np.log(R))
    coeff = np.linalg.svd(A/ref)[2][-1].conj()/ref
    mismatch = np.linalg.norm(A@coeff)/np.linalg.norm(A[:,:3]@coeff[:3])
    assert mismatch < 1e-6 and abs(k-seed)<.0001,(mismatch,k)
    x = np.linspace(start,8,round((8-start)* (2000 if fine else 1000))+1)
    y = np.log(x)
    inside = x<=R
    def column(fn,y,c):
        return (fn(y).T.reshape(-1,6,3)@c)
    Y = np.vstack([column(u,y[inside],coeff[:3]),column(v,y[~inside],coeff[3:])])
    state = sol.sol(y)
    a,q = system(x,state,K,J)
    X,M = Y[:,:3],Y[:,3:]/q[:,None]
    W = a[:,3:,:3]/q[:,None,None]**2
    ds = q/x
    norm = abs(X)**2
    energy = .5*(abs(k)**2*norm.sum(1)+(abs(M)**2).sum(1)
                 +np.einsum('ni,nij,nj->n',X.conj(),W,X).real)
    def integral(f):
        return cumulative_simpson(ds*f,x=x,initial=0)
    def at(r):
        return np.argmin(abs(x-r))
    E = integral(energy)
    unit = E[at(2)]
    E /= unit
    # Rotate the two matter components to their asymptotic orbital basis.
    def flux(U,P):
        return (1j*k*U*P.conj()).real/unit
    F = flux(X@basis(J,1),M@basis(J,1))
    rate = -2*k.imag
    balance = max(abs(F.sum(1)-rate*E))/rate
    median = np.interp(.5,E[:at(2)+1],x[:at(2)+1])
    peak = x[np.argmax((ds*energy)[:at(2)+1])]
    frac = lambda r:F[at(r)]/F[at(r)].sum()
    optical = np.sqrt(J*(J+1)*(1-state[2]))*np.exp(state[3])/x
    turns = x[np.where(np.diff(np.sign(optical-k.real)))[0]]
    row = [int(fine),k.real,-k.imag,mismatch,balance,min(energy)/unit,
           median,peak,E[at(.6)],E[at(1)],*frac(6),*frac(8),len(turns)]
    print(*row,flush=True)
    assert balance<1e-4 and min(energy)>-1e-7*unit
    if diagnostic:
        diagnostic(fine,k,x,state,X,M,q,W,a,unit)
    return row,np.column_stack([x,ds*energy/unit,E,F[:,:2].sum(1),F[:,2],optical,
                               *(norm.T/unit)])


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    nearby = np.loadtxt(out.parent/'phase179/nearby.csv',delimiter=',',skiprows=1)
    rows = []
    for fine in [False,True]:
        sol = None
        for i in range(25):
            sol = static(i/80,sol,fine)
        setup = prepare(sol,fine)
        for i,(_,w,g,_) in enumerate(nearby):
            row,data = reconstruct(sol,w-1j*g,setup,fine)
            rows.append(row)
            if fine:
                base.save(out,'mode%d'%(i+1),'x energy_per_x enclosed sigma_flux maxwell_flux optical u2 v2 z2',data[::8])
    base.save(out,'summary','fine omega gamma mismatch balance min_energy median peak within06 within1 l7_6 l9_6 EM_6 l7_8 l9_8 EM_8 turns',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
