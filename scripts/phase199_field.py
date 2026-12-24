"""Box spectral test of radial-twist cycle correlations. Quasistatic Maxwell."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh, eigh_tridiagonal
from phase168 import profile, potential
from phase198 import model, coefficients, local


def compute(sol,R,h):
    n = round(R/h)
    x = (np.arange(n)+.5)*h
    F,V = sol.sol(np.log(x))
    W = h*(x*np.sin(F))**2
    dq = model.qp(F)*V*h/x  # V is dF/dlog(x), this grid is uniform in x.
    assert abs(dq.sum()-1)<1e-5
    G = np.minimum.outer(x,x)**2/(3*np.maximum.outer(x,x))
    # Derivative in the first argument. Symmetric prescription at coincidence.
    Gx = G*np.where(x[:,None]<x,2.,np.where(x[:,None]>x,-1.,.5))/x[:,None]
    A = np.diag(W)+dq[:,None]*G*dq
    I = A.sum()
    k = A.sum(axis=0)/I
    m = x**2@dq
    # Twist stiffness with free flux at the endpoints.
    face = x[:-1]+h/2
    links = (face*np.sin(sol.sol(np.log(face))[0]))**2/h
    P = np.diag(np.r_[0,links]+np.r_[links,0])-np.diag(links,1)-np.diag(links,-1)
    t,U = eigh(P,A,driver='gvd')
    assert abs(t[0])<1e-7 and t[1]>0
    nu,U = np.sqrt(t[1:]),U[:,1:]
    assert np.max(abs(k@U))<1e-6
    # Radial Dirichlet cell-centre stencil, psi=x delta F.
    diag = potential(sol,x,False)+2/h**2
    diag[[0,-1]] += 1/h**2
    r,Z = eigh_tridiagonal(diag,np.full(n-1,-1/h**2))
    assert min(r)>0
    w,Y = np.sqrt(r),Z/np.sqrt(1.5*h)
    # Local coefficients per unit psi. Shell displacement is -psi/V.
    d = -dq/V
    B = Gx*dq[None,:]
    T = (np.diag(2*h*x*np.sin(F)*np.cos(F)+d*B.sum(axis=1))+d[:,None]*B)/I
    T -= np.outer(T.sum(axis=1),k)
    C = m*T-2*(np.diag(x*d)-np.outer(x*d,k))
    # Dilation control, including finite-box boundary effects.
    trial = 1/(1+x*x)
    dilation = -x*V
    f0 = dilation@T@trial
    c0 = dilation@C@trial
    g,q = Y.T@T@U,Y.T@C@U
    contribution = -.5*g*q/(w[:,None]+nu)
    # Diagnostic only: suppress radial displacements outside the core.
    mask = np.exp(-(x/2)**4)
    masked = Y.T*mask
    core = -.5*(masked@T@U)*(masked@C@U)/(w[:,None]+nu)
    rows = []
    for cutoff in [1,2,4,8,16,32,64]:
        smooth = np.exp(-(w/cutoff)**2)@contribution@np.exp(-(nu/cutoff)**2)
        sharp = contribution[w<=cutoff][:,nu<=cutoff].sum()
        interior = np.exp(-(w/cutoff)**2)@core@np.exp(-(nu/cutoff)**2)
        rows.append([R,h,cutoff,smooth,sharp,contribution.sum(),interior])
    return [R,h,I,m,f0,c0,w[0],nu[0]],rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    checks,results = [],[]
    I,_,f,c = local(coefficients(80,24000))
    print('reference',I,f,c,flush=True)
    for R,h in [(8,.025),(16,.05),(16,.025),(16,.0125),(32,.025),(32,.0125)]:
        check,rows = compute(sol,R,h)
        print(check,[round(float(r[3]),5) for r in rows],flush=True)
        checks.append(check)
        results.extend(rows)
    model.save(out,'boxes','radius step inertia m f curvature lowest_radial lowest_twist',checks)
    model.save(out,'spectrum','radius step cutoff smooth sharp all_modes windowed',results)


if __name__=='__main__':
    run(Path(sys.argv[1]))
