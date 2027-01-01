"""Two operator inner products for a fixed state, clock and observable."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm
from phase193 import R, modular, project, save

u,w = np.polynomial.legendre.leggauss(32)
nodes = list(zip((u+1)/2,w/2))


def run(out):
    rows = []
    I,Z = np.eye(2),np.zeros((2,2))
    J = np.block([[Z,I],[-I,Z]])
    for r in np.genfromtxt(out/'rotation.csv',names=True,delimiter=','):
        x,z = r['variance'],r['pq_skew']
        V = np.block([[x*I,-z*R],[z*R,x*I]])
        G = modular(V)
        # Imaginary modular-time action on the first linear observable.
        C = sum(b*expm(-1j*(1-s)*G)@(V+.5j*J) for s,b in nodes)
        err = max(np.linalg.norm(C.imag),np.linalg.norm(G@C-J))
        B,_ = project(C.real,G)
        assert max(err,np.linalg.norm(B))<1e-9
        rows.append([r['beta'],r['omega'],r['projected'],B[1,0],err])
    save(out,'metrics','beta omega symmetric canonical identity_error',rows)

    rows = []
    shift = np.roll(np.eye(3),1,axis=0)
    Q = np.diag([-1.,0.,1.])
    for theta in (-.4,0.,.4):
        H = np.exp(1j*theta)*shift
        H += H.conj().T.copy()
        d,U = np.linalg.eigh(H)
        p = np.exp(-d)
        p /= p.sum()
        def power(s):
            return (U*p**s)@U.conj().T
        rho = power(1)
        D = 1j*(H@Q-Q@H)
        sym = ((rho@D+D@rho)/2).diagonal().real/rho.diagonal().real
        def km(A):
            return sum(b*power(s)@A@power(1-s) for s,b in nodes)
        C = np.column_stack([km(np.diag(col)).diagonal() for col in np.eye(3)])
        assert np.linalg.eigvalsh(C).min()>0
        can = np.linalg.solve(C,km(D).diagonal())
        err = np.linalg.norm(km(D)+1j*(rho@Q-Q@rho))
        assert max(err,np.linalg.norm(can))<1e-9
        assert (np.linalg.norm(sym)>1e-4)==(theta!=0)
        rows.append([theta,*sym,np.linalg.norm(can),err])
    save(out,'ring','theta sym_minus sym_middle sym_plus canonical_norm identity_error',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
