"""Test whether winding observations determine the sigma Poisson bracket."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save
from phase207 import core, eye, rule


def twist(x,a,b):
    U = core(x,eye)
    angle = a*U[...,3]+b
    z = (U[...,1]+1j*U[...,2])*np.exp(1j*angle)
    U[...,1],U[...,2] = z.real,z.imag
    return U


def evaluate(x,w,h,a,b,axis):
    def field(y):
        return twist(y,a,b)
    U = field(x)
    D = np.stack([(field(x+h*e)-field(x-h*e))/(2*h) for e in eye],axis=-1)
    M = np.concatenate([U[...,None],D],axis=-1)
    rho = -np.linalg.det(M)/(2*np.pi**2)
    # Translation derivative along the selected axis.
    dU = (field(x-h*eye[axis])-field(x+h*eye[axis]))/(2*h)
    B = []
    for e in np.eye(4):
        A = M.copy()
        A[...,1+axis] = -e
        B.append(-np.linalg.det(A)/(2*np.pi**2))
    B = np.stack(B,axis=-1)
    current = np.sum(B*dU,axis=-1)
    assert np.max(abs(current-rho)) < 1e-10
    assert np.max(abs(np.sum(B*U,axis=-1))) < 1e-10
    # The relevant diagonal cofactor is the squared transverse area.
    # Project out finite-difference components normal to the unit sphere.
    tangent = D-U[...,None]*np.sum(D*U[...,None],axis=-2,keepdims=True)
    other = [j for j in range(3) if j!=axis]
    E = tangent[...,other]
    area2 = np.linalg.det(E.swapaxes(-1,-2) @ E)
    assert np.max(abs(np.sum(B*B,axis=-1)-area2/(2*np.pi**2)**2)) < 1e-10
    return (rho,current,np.sum(w*rho),np.sum(w*np.sum(B*B,axis=-1)),
            np.sum(w*np.sum(dU*dU,axis=-1)))


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    previous = {}
    for N in (64,128,256):
        r,wr = rule(N)
        t,wt = rule(16)
        mu = 2*t-1
        phi = np.arange(8)*np.pi/4
        z = np.outer(np.sqrt(1-mu**2),np.exp(1j*phi))
        u = np.stack([z.real,z.imag,np.broadcast_to(mu[:,None],z.shape)],axis=-1)
        x = r[:,None,None,None]*u
        w = 4*np.pi*np.outer(r*r*wr,wt)[:,:,None]/len(phi)
        for axis,name,a,b in [(i,*case) for i in (2,0) for case in
                              [('base',0.,0.),('rotation',0.,.7),('shear',2.,0.)]]:
            rho,current,Q,K,I = evaluate(x,w,.02/N,a,b,axis)
            if name=='base':
                ref = rho,current,K,I
            dr = np.sum(w*abs(rho-ref[0]))
            dj = np.sum(w*abs(current-ref[1]))
            if N==256:
                assert max(abs(Q-1),dr,dj)<.001
                oldK,oldI = previous[axis,name]
                assert max(abs(K/oldK-1),abs(I/oldI-1))<.001
                if name=='shear':
                    assert abs(I/ref[3]-1)>.01
                    if axis==2:
                        assert abs(K/ref[2]-1)<1e-6
                    else:
                        assert abs(K/ref[2]-1)>.01
                else:
                    assert max(abs(K/ref[2]-1),abs(I/ref[3]-1))<1e-10
            previous[axis,name] = K,I
            rows.append([N,'xyz'[axis],name,Q,dr,dj,K,I,K/ref[2],I/ref[3]])
    save(out,'bracket','grid axis map degree density_L1 current_L1 bracket inertia bracket_ratio inertia_ratio',rows)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
