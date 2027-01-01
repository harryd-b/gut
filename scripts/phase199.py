"""Reduced oscillator vacuum response per unit effective Planck constant."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh
from phase198 import coefficients, local, model
from phase195 import alpha


def vacuum(freq, coupling, probe):
    # Mass-normalized coordinates, H = (p_r - coupling.a)^2/2 + ...
    n = len(freq)
    shift = np.eye(2*n)
    shift[n,1:n] = -coupling
    H = shift.T@np.diag(np.r_[freq**2,np.ones(n)])@shift
    S = np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
    L = np.linalg.cholesky(H)
    eig,U = np.linalg.eigh(1j*L.T@S@L)
    T = np.linalg.solve(L.T,U)
    cov = ((T*abs(eig))@T.conj().T).real/2
    assert np.max(abs(S@H@cov-cov@H@S))<1e-8
    return eig[n:].sum()/2,probe@cov[1:n]@shift[n]


def test(widths):
    data = coefficients(80,24000,False,widths)
    s,K,L,m,b,P,B,C = data
    I,D,f,F = local(data)
    eig,U = eigh(s*P,D)
    w,nu = np.sqrt(C/B),np.sqrt(eig)
    freq = np.r_[w,nu]
    g,q = U.T@f/np.sqrt(B),U.T@F/np.sqrt(B)
    limit = .5*np.sum(g*q/(w+nu))
    def value(j,b=0):
        return vacuum(freq,-j*g+b*q,q)
    j,h = .0001,.0001
    corr = value(j)[1]
    derivative = (value(j,-h)[0]-value(j,h)[0])/(2*h)
    assert abs(value(0)[1])<1e-10 and abs(value(-j)[1]+corr)<1e-10
    np.testing.assert_allclose([corr/j,derivative/j],limit,rtol=1e-5,atol=1e-6)
    return [limit,corr/j,derivative/j,np.sqrt(3/(2*alpha)/(2*B*w))/s]


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for name,widths in [('narrow',[.5]),('primary',[1.]),('wide',[2.]),
                       ('three',[.5,1.,2.]),('five',2.**np.arange(-2,3)),
                       ('seven',2.**np.arange(-3,4)),('nine',2.**np.arange(-4,5))]:
        rows.append([name,*test(widths)])
    model.save(out,'vacuum','basis analytic covariance probe rms_fraction',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
