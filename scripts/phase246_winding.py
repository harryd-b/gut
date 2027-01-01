"""Separated-point free-vacuum control for the actual cubic winding density."""
import csv
from itertools import permutations
import numpy as np
from scipy.special import roots_legendre
from phase246_records import OUT


def parity(p):
    return (-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))


def test(r,n):
    # Scale the integration variable before integrating over both time signs.
    x,w=roots_legendre(n)
    t=np.tan(np.pi*x/2)
    wt=w*(1+t*t)*np.pi/2
    unit=np.array([2.,-3.,6.])/7
    u=1+t*t
    # r^4 times the spatial cross derivative of the massless Euclidean propagator.
    C=(np.eye(3)-4*np.outer(unit,unit)/u[:,None,None])/(2*np.pi**2*u[:,None,None]**2)
    wick=np.zeros(n)
    perms=list(permutations(range(3)))
    for p in perms:
        for q in perms:
            wick+=parity(p)*parity(q)*C[:,p,q].prod(1)
    np.testing.assert_allclose(wick,6*np.linalg.det(C),atol=1e-17)
    scalar=(wt@(1/(4*np.pi**2*u)))/r
    winding=(wt@wick)/(4*np.pi**4*r**11)
    assert abs(r*scalar-1/(4*np.pi))<1e-12
    np.testing.assert_allclose(winding*r**11,-63/(512*np.pi**9),atol=0,rtol=1e-11)
    return [n,r,scalar,r*scalar,winding,r*winding,r**11*winding]


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    with (OUT/'winding.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('order d scalar d_scalar f6_density d_f6_density d11_f6_density'.split())
        for n in (48,96,192):
            for d in (2,4,8,16,32,64):
                writer.writerow(test(d,n))
