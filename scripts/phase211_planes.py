"""Signed winding and material current from spacetime determinants."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial.transform import Rotation
from phase161 import save
from phase207 import core, jac, eye, rule


def measure(x,h,V,W):
    U = core(x,eye)
    D = jac(x,eye,h)
    def moved(dt):
        return core((x-dt*V) @ Rotation.from_rotvec(dt*W).as_matrix(),eye)
    dU = (moved(h)-moved(-h))/(2*h)
    four = np.concatenate([U[...,None],D],axis=-1)
    rho = -np.linalg.det(four)/(2*np.pi**2)
    J = []
    for i in range(3):
        M = four.copy()
        M[...,i+1] = -dU
        J.append(-np.linalg.det(M)/(2*np.pi**2))
    return rho,np.stack(J,axis=-1)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    V = np.array([.2,-.1,.3])
    W = np.array([.3,.4,-.2])
    rows = []
    for N in (40,80,160):
        r,w = rule(N)
        s = 1.5*(r-.5)
        ds = 1.5*w
        phi = np.arange(8)*np.pi/4
        for name,n in [('z',eye[2]),('tilt',np.array([.36,.48,.8]))]:
            b = np.cross(n,eye[0])
            b /= np.linalg.norm(b)
            circle = np.outer(np.cos(phi),b)+np.outer(np.sin(phi),np.cross(n,b))
            # Integrate over the disk inside the compact support.
            length = np.sqrt(.75**2-s*s)
            x = s[:,None,None,None]*n+(np.outer(length,r)[:,:,None,None]*circle)
            area = 2*np.pi*np.outer(length**2,r*w)/len(phi)
            rho,J = measure(x,.04/N,V,W)
            p = np.einsum('ij,ijk->i',area,rho)
            P = np.einsum('ij,ijkl->il',area,J)
            spin = P-p[:,None]*V
            exact = (p*s)[:,None]*np.cross(W,n)
            scale = np.max(p)
            err = np.max(np.linalg.norm(spin-exact,axis=1))/scale
            leak = np.max(abs(spin@n))/scale
            # H displacement variation and normal current for unit
            # translation and unit velocity along V (time at rest).
            a = -(V@n)*p
            bflux = P@n
            pairing = ds @ (a*bflux)
            reverse = ds @ ((-a[::-1])*(-bflux[::-1]))
            assert abs(reverse-pairing)<1e-12 and pairing<0
            assert max(err,leak,abs(ds@p-1))<.001
            rows.append([N,name,ds@p,err,leak,np.max(np.linalg.norm(spin,axis=1)),
                         pairing,reverse])
    save(out,'planes','grid axis degree vector_error normal_leak peak_spin pairing reversed',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
