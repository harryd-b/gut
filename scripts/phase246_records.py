"""Local-phase-invariant diagonal comparison for the Phase 148 controls."""
from pathlib import Path
import csv
import numpy as np
from scipy.linalg import expm

OUT=Path(__file__).resolve().parents[1]/'data'/'phase246'


def generator(rho):
    p,U=np.linalg.eigh(rho)
    assert min(p)>0
    return (U*(-np.log(p)))@U.T


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    D=np.diag([.75,.25])
    product=np.kron(D,D)
    v=np.sqrt([.75,0,0,.25])
    K0=generator(product)
    rows=[]
    for label,rho in [('product',product),('classical',np.diag([10,2,2,2])/16),
                      ('entangled',.9*np.outer(v,v)+.1*product)]:
        for i in (0,1):
            np.testing.assert_allclose(np.trace(rho.reshape(2,2,2,2),axis1=i,axis2=i+2),D)
        K=generator(rho)
        for t in (.125,.25,.5,1.):
            echo=expm(1j*t*K0)@expm(-1j*t*K)
            amp=np.diag(echo)
            phase=np.angle(amp[0]*amp[3]*np.conj(amp[1]*amp[2]))
            if label!='entangled':
                np.testing.assert_allclose(phase,t*np.log(5 if label=='classical' else 1),atol=1e-12)
            rows.append([label,t,phase,min(abs(amp)),np.linalg.norm(K@K0-K0@K),
                         np.linalg.norm(echo-expm(-1j*t*(K-K0)))])
    with (OUT/'records.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('state tau conditional_phase min_return commutator_norm subtraction_error'.split())
        writer.writerows(rows)


if __name__=='__main__':
    run()
