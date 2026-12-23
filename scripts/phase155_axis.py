"""Supplementary orientation-sphere test, independent of electron inputs."""
import csv
from math import comb, pi
from pathlib import Path
import sys
import numpy as np


def probe(k, order):
    # Symmetric tensor powers of (cos(theta/2), exp(i phi) sin(theta/2)).
    z, w = np.polynomial.legendre.leggauss(order)
    p = 2*pi*np.arange(2*order)/(2*order)
    u = np.sqrt((1+z[:,None])/2)
    v = np.sqrt((1-z[:,None])/2)*np.exp(1j*p)
    states = np.stack([np.sqrt(float(comb(k,i)))*u**(k-i)*v**i
                       for i in range(k+1)],axis=-1)
    def project(f):
        return (k+1)/(4*order)*np.einsum('x,xy,xyi,xyj->ij',w,f,states,states.conj())
    n = [2*u*v.real,2*u*v.imag,z[:,None]+0*p]
    j = k/2
    m = j-np.arange(k+1)
    ladder = np.diag(np.sqrt((j-m[1:])*(j+m[1:]+1)),1)
    J = [(ladder+ladder.T)/2,(ladder-ladder.T)/(2j),np.diag(m)]
    err = max(np.linalg.norm(project(x)-a/(j+1)) for x,a in zip(n,J))
    identity = np.linalg.norm(project(np.ones_like(v))-np.eye(k+1))
    # Transition function winding, independent of sphere quadrature.
    transition = np.exp(1j*k*p)
    winding = np.angle(np.roll(transition,-1)*transition.conj()).sum()/(2*pi)
    if max(abs(winding-k), identity, err)>1e-12:
        raise ValueError((k, order, winding, identity, err))
    return [k,order,(-1)**k,winding,j,k+1,identity,err,
            np.linalg.eigvalsh(project(n[2]))[-1]]


if __name__ == '__main__':
    rows = [probe(k,order) for order in (16,32) for k in (0,1,2,3,9)]
    with (Path(sys.argv[1])/'axis.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('degree order sign winding lowest_j multiplicity identity_error vector_error max_z'.split())
        writer.writerows(rows)
