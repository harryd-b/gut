"""Projected transverse vacuum on a periodic grid and an independent current check."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh, block_diag
from phase161 import save


def pairs():
    with (Path(__file__).resolve().parents[1]/'data/phase215/models.csv').open() as f:
        result = [(int(r['u']),int(r['a'])/np.sqrt(12)) for r in csv.DictReader(f)
                  if r['D']=='12' and r['u'] in ('1','7')]
    assert len(result)==2
    return result


def modular(X,Y):
    L = np.linalg.cholesky(X)
    values,U = eigh(L.T @ Y @ L)
    nu = np.sqrt(values)
    assert min(nu)>.5
    eps = np.log1p(1/(nu-.5))
    S = L @ U
    inv = np.linalg.inv(S)
    Z = np.zeros_like(X)
    G = np.block([[Z,(S*(eps/nu)) @ S.T],
                  [-(inv.T*(eps*nu)) @ inv,Z]])
    cov = block_diag(X,Y)
    assert np.linalg.norm(G @ cov+cov @ G.T)<1e-9
    return nu,eps,G


def probes(x):
    # Disjoint odd bumps have zero mean, removing the compact mode.
    t = (x[:,None]-np.array([.25,.5,.75]))/.12
    F = t*np.maximum(1-t*t,0)**3
    F -= F.mean(axis=0)
    F /= np.linalg.norm(F,axis=0)
    assert np.max(abs(F.T @ F-np.eye(3)))<1.e-11
    return F


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    modes,records = [],[]
    for N in (128,256,512):
        x = np.arange(N)/N
        diff = np.roll(np.eye(N),1,axis=0)-np.eye(N)
        evals,U = eigh(diff.T @ diff)
        assert abs(evals[0])<1.e-10 and evals[1]>0
        U = U[:,1:]
        B = U.T @ probes(x)
        for L in (1.,4.):
            frequencies = np.sqrt(evals[1:])*N/L
            initial = None
            for u,q in pairs():
                # Fix z by the unit *zero-mode* gap only.
                z = 4*np.pi*q*q
                X = B.T @ ((z/(2*frequencies))[:,None]*B)
                Y = B.T @ ((frequencies/(2*z))[:,None]*B)
                nu,eps,G = modular(X,Y)
                if initial is None:
                    initial = z,X,Y,nu,eps,G
                z0,X0,Y0,nu0,eps0,G0 = initial
                b = z/z0
                scale = np.diag([np.sqrt(b)]*3+[1/np.sqrt(b)]*3)
                err = np.max(abs(G-scale @ G0 @ np.linalg.inv(scale)))
                corr = Y[0,1]/np.sqrt(Y[0,0]*Y[1,1])
                assert max(err,np.max(abs(nu-nu0)),np.max(abs(eps-eps0)),
                           np.max(abs(X-b*X0)),np.max(abs(Y-Y0/b)))<1.e-9
                records.append([N,L,u,X[0,0],Y[0,0],corr,*nu,*eps,G[0,3],err])
                for k in (1,2,3):
                    v = np.sqrt(2/N)*np.cos(2*np.pi*k*x)
                    weights = (U.T @ v)**2
                    omega = 2*np.pi*k/L
                    var = weights @ frequencies/(2*z)
                    # Sum of two independent chiral standing quadratures.
                    current = k/2
                    inferred = (2/L)*current/(2*q)**2
                    alpha = omega/(8*np.pi*var)
                    error = abs(var/inferred-1)
                    if N==512:
                        assert max(error,abs(alpha/q**2-1))<.0001
                    modes.append([N,L,u,k,omega,current,inferred,var,alpha,error])
    save(out,'modes','grid L u k omega Jvar current_Dvar grid_Dvar ratio rel_error',modes)
    save(out,'modular','grid L u X00 Y00 correlation nu1 nu2 nu3 eps1 eps2 eps3 G03 error',records)


if __name__=='__main__':
    run(Path(sys.argv[1]))
