"""Compact electric flux and fixed half-spin controls, without measured input."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from scipy.linalg import eigh_tridiagonal
from phase168 import profile
from phase161 import energies,save
from phase161_moment import compute


def rotor(alpha,params,n,edge):
    A,C,K,D,H = params
    # Phase 195 radial Laplace-Beltrami problem. j(j+1)=3/4.
    du = edge**1.5/n
    s = ((np.arange(n)+.5)*du)**(2/3)
    def inertia(r):
        return 2*alpha/3*(K*r**3+D*r/3)
    L = inertia(s)
    potential = alpha/2*(A*s+C/s)+3/(8*L)
    weight = L**1.5
    faces = inertia((np.arange(n+1)*du)**(2/3))**1.5
    faces[-1] *= 2
    coeff = 1/(2*(4*alpha*H/9)*du**2)
    d = coeff*(faces[:-1]+faces[1:])/weight+potential
    off = -coeff*faces[1:-1]/np.sqrt(weight[1:]*weight[:-1])
    E,U = eigh_tridiagonal(d,off,select='i',select_range=(0,1),tol=1e-12)
    return np.array([E[0],E[1]-E[0],s @ U[:,0]**2])


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    _,_,_,K,D,*_ = compute(5e-5,80,1e-8)
    y = np.linspace(-12,10,40001)
    F,V = profile().sol(y)
    H = simpson(np.exp(3*y)*V**2,x=y)+4*np.exp(30)*F[-1]**2
    params = (*energies(y,(F,V)),K,D,H)
    flux,states = [],[]
    for g in (.5,1.,2.):
        alpha = g*g/(4*np.pi)
        for n in (64,128,256):
            h = 2*np.pi/n
            # Periodic finite difference momentum squared, in angle units.
            row = np.zeros(n)
            row[[0,1,-1]] = np.array([2,-1,-1])/h**2
            eig = np.sort(np.fft.rfft(row).real)
            for L in (1.,3.):
                for m in (1,2):
                    ratio = g*g*eig[m]/(2*L)/(2*np.pi/L)
                    flux.append([g,n,L,m,ratio,alpha*m*m])
                    if n==256:
                        assert abs(ratio/(alpha*m*m)-1)<.0003
        results = []
        for n,end in [(4000,7.),(8000,7.),(16000,7.),(24000,9.)]:
            edge = end/np.sqrt(alpha)
            vals = rotor(alpha,params,n,edge)
            results.append(vals)
            states.append([g,alpha,n,edge,*vals])
        print(g,results[-1],np.max(abs(results[-1]/results[-2]-1)))
        assert min(results[-1])>0 and np.max(abs(results[-1]/results[-2]-1))<.001
    save(out,'flux','g grid L integer ratio exact',flux)
    save(out,'rotor','g alpha grid edge E0 gap mean_scale',states)


if __name__=='__main__':
    run(Path(sys.argv[1]))
