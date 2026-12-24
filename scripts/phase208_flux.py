"""Pull back the radial volume primitive and test its static curl."""
from pathlib import Path
import sys
import numpy as np
from phase161 import charge, save
from phase207 import rule, core, eye, core_measure, R


def candidate(x, S, A):
    y = x @ S.T
    r = np.linalg.norm(y,axis=-1)
    U = core(y,A)
    F = np.arctan2(np.linalg.norm(U[...,1:],axis=-1),U[...,0])
    # Continue the angular direction y/|y| even in the constant exterior.
    return x*(np.linalg.det(A)*charge(F)/(4*np.pi*r**3))[...,None]


def flux(S,A,n):
    t,w = rule(n)
    mu = 2*t-1
    phi = np.arange(2*n)*np.pi/n
    a = np.sqrt(1-mu[:,None]**2)*np.exp(1j*phi)
    u = np.stack([a.real,a.imag,np.broadcast_to(mu[:,None],a.shape)],axis=-1)
    return 16*np.pi*(w @ np.sum(candidate(2*u,S,A)*u,axis=-1).mean(axis=1))


def derivative(f,x,h):
    return np.column_stack([(f(x+h*e)-f(x-h*e))/(2*h) for e in eye])


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for shape,S in [('round',eye),('stretch',np.diag([2.,1.,.5]))]:
        for name,A in [('base',eye),('rotated',R),('reversed',-R)]:
            old = np.inf
            for n in (64,128,256):
                h = .032/n
                degree = core_measure(A,n)[1].sum()
                surface = flux(S,A,n)
                assert abs(surface-degree) < .001 and abs(surface-np.linalg.det(A)) < 1.e-8
                x = np.linalg.solve(S,[.3,0,.4])
                U = lambda z: core(z @ S.T,A)
                D = lambda z: candidate(z,S,A)
                rho = -np.linalg.det(np.column_stack([U(x),derivative(U,x,h)]))/(2*np.pi**2)
                div = np.trace(derivative(D,x,h))
                z = np.array([1.2,0.,1.6])
                M = derivative(D,z,h)
                curl = np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]])
                exact = -3*np.linalg.det(A)*np.cross(S.T@S@z,z)/(4*np.pi*np.linalg.norm(S@z)**5)
                err = max(abs(div-rho),np.linalg.norm(curl-exact))
                assert err < .35*old and err < 1.e-4
                old = err
                rows.append([shape,name,n,h,degree,surface,rho,div,curl[1],exact[1],err])
    save(out,'flux','shape frame n h degree sphere_flux rho divergence curl_y analytic_y max_error',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
