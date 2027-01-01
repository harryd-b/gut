"""Core derivatives, signed volume and two independent electric force integrals."""
from pathlib import Path
import sys
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import roots_legendre,expit
from phase161 import save


def rule(n):
    u,w = roots_legendre(n)
    return (u+1)/2,w/2


eye = np.eye(3)
Z = np.diag([-1.,-1.,1.])
X = np.diag([1.,-1.,-1.])
R = Rotation.from_rotvec([.5,-.9,.7]).as_matrix()
frames = {'aligned':eye,'axial':Z,'transverse':X,'generic':R}
cases = [(label,A,B) for name,M in frames.items() for label,A,B in [
    (name,eye,M),(name+'_reverse1',-eye,M),(name+'_reverse2',eye,-M),
    (name+'_reverse12',-eye,-M),(name+'_exchange',M,eye),
    (name+'_frame',-R,-R@M)]]


def core(x,A):
    r = np.linalg.norm(x,axis=-1)
    u = np.clip(4*r-2,-1+1e-10,1-1e-10)
    # Exactly linear angle near zero and flat vacuum outside 3/4.
    F = np.pi*(1-r)*expit(-2*u/(1-u*u))
    vec = (x@A.T)*(np.sin(F)/np.maximum(r,1e-30))[...,None]
    return np.concatenate([np.cos(F)[...,None],vec],axis=-1)


def jac(x,A,h):
    return np.stack([(core(x+h*e,A)-core(x-h*e,A))/(2*h) for e in eye],axis=-1)


def core_measure(A,n):
    r,w = rule(n)
    h = 1.e-3*96/n
    # For these O(3) hedgehogs the pullback density is radial.
    x = np.outer(r,[.36,.48,.8])
    four = np.concatenate([core(x,A)[...,None],jac(x,A,h)],axis=-1)
    shell = -2/np.pi*np.linalg.det(four)*r*r*w
    return jac(np.zeros(3),A,h)[1:,:],shell


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    measurements,forces = [],[]
    for n in [128,256]:
        r,w = rule(n)
        mu = 2*r-1
        t = r/(1-r)
        for label,A,B in cases:
            a,d1 = core_measure(A,n)
            b,d2 = core_measure(B,n)
            relative = np.linalg.det(a.T@b)/np.sqrt(np.linalg.det(a.T@a)*np.linalg.det(b.T@b))
            q1,q2 = d1.sum(),d2.sum()
            assert max(abs(abs(q1)-1),abs(abs(q2)-1),abs(q1*q2-relative))<.001
            measurements.append([n,label,relative,q1,q2])
            for sep in (2,4,8,16,32):
                half = sep/2
                rho = half*t
                # Subtract isolated fields in the Maxwell momentum tensor.
                p = np.stack([rho,half*np.ones_like(rho)],axis=-1)
                left = q1*p/np.linalg.norm(p,axis=1)[:,None]**3
                right = q2*p*[1,-1]/np.linalg.norm(p,axis=1)[:,None]**3
                def stress(e):
                    return (e[:,0]**2-e[:,1]**2)/2
                cross = stress(left+right)-stress(left)-stress(right)
                flux = .5*w@(rho*cross*half/(1-r)**2)
                # Average the external field across the second core.
                z = sep + r[:,None]*mu
                dist2 = sep**2+r[:,None]**2+2*sep*r[:,None]*mu
                volume = q1*d2@(z/dist2**1.5)@w
                # At the separating plane both gradients vanish exactly.
                assert not np.any(jac(np.array([0.,0.,half]),A,1e-4))
                assert abs(flux-volume)*sep**2<1e-9
                assert abs(flux*sep**2-relative)<.001
                forces.append([n,label,sep,flux,volume,flux*sep**2,0.])
    save(out,'cores','samples case relative degree1 degree2',measurements)
    save(out,'compact','samples case distance plane volume scaled sigma',forces)
    print(measurements[-6:])


if __name__=='__main__':
    run(Path(sys.argv[1]))
