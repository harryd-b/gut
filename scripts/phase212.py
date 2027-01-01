"""Tetrahedral area-preserving flow, angular strain and optimized static energy."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicHermiteSpline
from scipy.special import roots_legendre
from phase168 import base, profile

K = 4/35


def rhs(Y):
    # Each coordinate contains position and its two unit tangent derivatives.
    result = np.empty_like(Y)
    for i in range(3):
        a,b,c = Y[i],Y[(i+1)%3],Y[(i+2)%3]
        result[i] = a*(b[0]**2-c[0]**2)
        result[i,1:] += 2*a[0]*(b[0]*b[1:]-c[0]*c[1:])
    return result


def angular(n,steps):
    # Sign flips commute with this flow. Cluster nodes near the three
    # axes in one octant, restoring reflection symmetry for cross terms.
    u,w = roots_legendre(n)
    t = (u+1)*np.pi/4
    theta,phi = (a.ravel() for a in np.meshgrid(t,t,indexing='ij'))
    z = np.cos(theta)
    w = np.outer(w,w).ravel()*np.sin(theta)*np.pi/8
    s,c,r = np.sin(phi),np.cos(phi),np.sqrt(1-z*z)
    Y = np.array([[r*c,z*c,-s],[r*s,z*s,c],[z,-r,0*z]])
    h = 1/steps
    rows = []
    for j in range(3*steps+1):
        k = rhs(Y)
        if j%(steps//20)==0:
            A = np.sum(Y[:,1:]**2,axis=(0,1)) @ w
            slope = 2*np.sum(Y[:,1:]*k[:,1:],axis=(0,1)) @ w
            J = np.sum(Y[:,0].T*np.cross(Y[:,1].T,Y[:,2].T),axis=1)
            tensor = np.diag((k[:,0]**2) @ w)
            rows.append([n,steps,j*h,A,slope,J@w,np.max(abs(J-1)),
                         np.max(abs(tensor-np.eye(3)*K/3))])
        if j==3*steps:
            break
        b = rhs(Y+h*k/2)
        d = rhs(Y+h*b/2)
        e = rhs(Y+h*d)
        Y += h*(k+2*b+2*d+e)/6
    return np.array(rows)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    y = np.linspace(-12,10,12001)
    F,V = sol.sol(y)
    x = np.exp(y)
    g,c = base.energies(y,(F,V))
    S = np.sin(F)**2
    Sy = np.sin(2*F)*V
    angular_rows,energies = [],[]
    for n,steps in [(16,40),(32,80),(64,160)]:
        rows = angular(n,steps)
        angular_rows.extend(rows)
        print('grid',n,rows[-1],flush=True)
        A = CubicHermiteSpline(rows[:,2],rows[:,3],rows[:,4])
        for a in (0,.25,.5,1,2,3):
            t = a*S
            excess = simpson(x*S*(A(t)-2+K*(a*Sy)**2),x=y)
            slope = simpson(x*S*(A(t,1)*S+2*K*a*Sy**2),x=y)
            scale = np.sqrt(c/(g+excess))
            energies.append([n,a,(g+c+excess)/2,scale,np.sqrt((g+excess)*c),scale*slope/2])
    base.save(out,'angular','nodes steps_per_unit time A slope degree max_area_error tensor_error',angular_rows)
    base.save(out,'static','nodes amplitude fixed_energy scale optimized_energy slope',energies)
    assert np.min(rows[1:,4])>0 and np.max(rows[:,6:])<1.e-3
    assert abs(A(0,2)-20*K)<.01


if __name__ == '__main__':
    run(Path(sys.argv[1]))
