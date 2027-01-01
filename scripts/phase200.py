"""Projected Gaussian susceptibility at fixed angular velocity, per hbar*."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from phase168 import profile, potential, base

cuts = np.array([.5,1,2,4,8,16])


def solve(sol,R,h):
    n = round(R/h)-1
    x = h*np.arange(1,n+1)
    F,V = sol.sol(np.log(x))
    S,C = np.sin(F),np.cos(F)
    Fp = V/x
    dq = base.qp(F)*Fp*h
    assert abs(dq.sum()-1)<2e-5
    G = np.minimum.outer(x,x)**2/(3*np.maximum.outer(x,x))
    Gx = G*np.where(x[:,None]<x,2.,np.where(x[:,None]>x,-1.,.5))/x[:,None]
    A = Gx@dq
    I = h*sum((x*S)**2)+dq@G@dq
    m = (x*x)@dq
    # Dirichlet on both reduced tangent fields.
    off = np.full(n-1,-1/h**2)
    lam,Y = eigh_tridiagonal(2/h**2+potential(sol,x,False),off)
    lam0 = eigh_tridiagonal(2/h**2+2/x**2,off,eigvals_only=True)
    w,w0 = np.sqrt(lam),np.sqrt(lam0)
    Y /= np.sqrt(1.5*h)
    H = x*S
    # Discretize H''/H by the same stencil that acts on H. Keep
    # the background at the wall, with Dirichlet fluctuation there.
    wall = R*np.sin(sol.sol(np.log(R))[0])
    Vt = np.diff(np.r_[0.,H,wall],2)/(h*h*H)
    M = np.eye(n)*h+np.outer(dq/H,dq/H)*G
    K = h*(np.diag(2/h**2+Vt)+np.diag(off,1)+np.diag(off,-1))
    t,Z = eigh(K,M,driver='gvd')
    # Keep collective orientation outside the fluctuation determinant.
    overlap = abs(H@M@Z[:,0])/np.sqrt(I)
    assert overlap>.95 and t[0]>0
    nu,Z = np.sqrt(t[1:]),Z[:,1:]
    # Coriolis and probe vertices in regular tangent coordinates.
    d = -base.qp(F)*h/x
    T = np.diag(2*h*x*S*C+d*A)+d[:,None]*Gx*dq[None,:]
    T = Y.T@T@(Z/H[:,None])
    Q = Y.T@((2*x*d/H)[:,None]*Z)
    # Quadratic dipole and inertia in geodesic coordinates.
    p,y = Y/x[:,None],Z/x[:,None]
    p2,y2 = p*p,y*y
    qr = -2*S*C/np.pi
    qt = -.8*S*C/np.pi
    polar = .4*Fp/np.pi
    def second(test,derivative):
        return (-h*derivative*qr)@p2, (h*(test*polar-derivative*qt))@y2
    mr,mt = second(x*x,2*x)
    ir,it = second(2*(G@dq),2*A)
    # Mixed derivative of G includes the unit diagonal delta function.
    u = base.qp(F)[:,None]*p
    D = -2*G/np.outer(x,x)
    ir += h*(u*u).sum(axis=0)+h*h*(u*(D@u)).sum(axis=0)
    ir += (h*x*x*np.cos(2*F))@p2
    it += (h*x*x*(1-.8*S*S))@y2
    rows = []
    for cut in cuts:
        a,b,a0 = [np.exp(-(v/cut)**2) for v in (w,nu,w0)]
        weight = np.outer(a,b)/(2*(w[:,None]+nu))
        pairI = (weight*T*T).sum()
        pairM = (weight*T*Q).sum()
        directI = .5*((a*a/w)@ir+(b*b/nu)@it)
        directM = .5*((a*a/w)@mr+(b*b/nu)@mt)
        # Vacuum radial and axial modes have identical spectra.
        var = (a0*a0/w0).sum()
        vacuumI = (1+2/3)*var/2-(4/1.5)*var/4
        # Completing the free multiplet adds the orthogonal polar partner.
        completeI = vacuumI+var/6-(4/3)*var/4
        assert abs(completeI)<1e-10
        deltaI = directI-pairI-vacuumI
        deltaM = directM-pairM
        correction = deltaM/I-m*deltaI/I**2
        rows.append([R,h,cut,I,m,t[0],overlap,directI,pairI,vacuumI,deltaI,
                     directM,pairM,deltaM,correction,completeI])
    return rows


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    sol = profile()
    rows = []
    for R,h in [(8,.025),(16,.05),(16,.025),(32,.05),(32,.025),(48,.05),(64,.05),(64,.025)]:
        block = solve(sol,R,h)
        print(R,h, np.round([r[-2] for r in block],5),flush=True)
        rows.extend(block)
    base.save(out,'matched','R h cutoff I m lowest overlap directI pairI vacuumI connectedI directM pairM connectedM correction completeVacuumI',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
