"""Signed controls added after both original Phase 159 examples gave D=0."""
import importlib
from pathlib import Path
import sys
import numpy as np

prior = importlib.import_module("phase159_event")
core = importlib.import_module("phase160")


def imbalanced(delta):
    k,E = prior.build(0)
    # F -> F + i delta exp(3iz) [exp(-3it) - cos(x) exp(-i sqrt(10)t)].
    # G is unchanged. The additional term vanishes to first spatial order at the event.
    for j,p in enumerate(k):
        coeff = 1 if j==0 else (-.5 if p[0]!=0 else 0)
        if not coeff:
            continue
        P = np.eye(3)-np.outer(p,p)/(p@p)
        U = P@prior.a@P-.5*P*np.trace(P@prior.a)
        E[j] += 1j*delta*coeff*U/np.sum(U*prior.detectors[0])
    w = np.linalg.norm(k,axis=1)
    D = np.einsum('aij,nij->na',prior.detectors,E)
    deriv = 1j*D.T@np.column_stack((k,-w))
    J = np.array([deriv[0].real,deriv[0].imag,deriv[1].real,deriv[1].imag])
    core.check(max(abs(D.sum(axis=0)))<1e-12 and
               abs(np.linalg.det(J)-(3-np.sqrt(10)))<1e-12,J)
    return k,2*E/w[:,None,None]**2


def main(out):
    rows = []
    for delta in (-.5,.5):
        k,H = imbalanced(delta)
        ref = core.measure(k,H)
        print(delta,ref)
        core.check(abs(ref[2])>.01,ref)
        if delta<0:
            previous = ref
        else:
            # The deformation also reverses Px. Align momenta by a proper half turn.
            core.check(max(abs(ref[2:]-previous[2:]*[-1,1,-1,1,1,1]))<1e-10,ref)
            R = np.diag([-1.,-1.,1.])
            aligned = core.measure(k@R,R@H@R)
            core.check(max(abs(aligned[2:]-previous[2:]*[-1,1,1,1,1,1]))<1e-10,aligned)
        for L in (.25,.5,1,2,4,16):
            p = k/L
            w = np.linalg.norm(p,axis=1)
            for t in (-.1,-.001,0,.001,.1):
                h = H*np.sqrt(L)*np.exp(-1j*w[:,None,None]*t*L)
                r = core.measure(p,h)
                expected = r[[1,0,2,3,4,5,6,7]]
                core.check(max(abs(core.measure(p,h.conj())-expected*[1,1,-1,1,1,1,1,1]))<1e-10,r)
                core.check(max(abs(core.measure(-p,h)-expected*[1,1,-1,1,-1,-1,-1,1]))<1e-10,r)
                core.check(max(abs(r-core.measure(p,h,.39)))<1e-10,r)
                core.check(max(abs(r[:3]-ref[:3]))<1e-10 and
                           max(abs(r[3:]*L-ref[3:]))<1e-10,r)
                rows.append([delta,L,t,*r,r[2]/r[-1]])
    core.save(out,'signed','delta L t_over_L Nplus Nminus D E Px Py Pz mass D_over_mass',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
