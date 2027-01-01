"""Complex continuation, local counts and finite-interval concentration."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import gammaln
from phase178 import (profile,base,orders,inside,initial,ray,generator,wr,
                      outgoing,march)


def problem(sol,j,fine=False,band=False):
    R,start,n,angle = (1.15,.005,340,1.10) if fine else (.92,.01,210,.95)
    h = (.012 if fine else .023)/j
    length = (22 if fine else 16)/j
    if band:
        length = 10.
        angle = .84
    x,a,y = inside(sol,j,R,h,start,n)
    z,fv = ray(sol,R,h,angle,length)
    b = generator(z,fv,j)
    l = orders(j)
    norm = sum((l+1)*np.log(2)+gammaln(l+1.5)-.5*np.log(np.pi))
    def det(k,mode=False):
        k = np.atleast_1d(k).astype(complex)
        assert np.min(((z[0]-R)*k).imag)>0
        u = march(x,a,k,initial(y,k))
        g = march(z,b,k,outgoing(j,k,z[0]))
        W = wr(g,u)
        if mode:
            return np.linalg.svd(W[0])[2][-1].conj(),y
        return np.linalg.det(W)*np.exp(3j*k*z[0]+sum(l)*np.log(-1j*k)-norm)
    return det


def locate(det,guess):
    k = guess
    for _ in range(15):
        f,g = det([k,k+1e-5])
        change = f*1e-5/(g-f)
        k -= change
        if abs(change)<1e-9:
            break
    assert abs(change)<1e-6,(guess,k,change)
    return k


def count(det,k):
    y = det(k)
    d = np.angle(np.roll(y,-1)/y)
    return round(sum(d)/(2*np.pi)),min(abs(y)),max(abs(d))


def concentration(sol,j,k,det):
    # Recover regular column combination, integrate it outwards to x=1.2.
    weights,y = det(k,True)
    x,a,_ = inside(sol,j,1.2,.002,.005,340)
    state = (y@weights)[None,:,None]
    density = [np.linalg.norm(state[0,:3])**2]
    for i in range(0,len(x)-2,2):
        state = march(x[i:i+3],a[i:i+3],np.array([k]),state)
        density.append(np.linalg.norm(state[0,:3])**2)
    x = x[::2]
    core = x<=.600001
    return np.trapezoid(np.array(density)[core],x[core])/np.trapezoid(density,x)


def run(out):
    sol = profile()
    rows = []
    guess = 3.17715-.36736j
    for j in np.arange(2.,8.01,.25):
        coarse = problem(sol,j)
        k = locate(coarse,guess)
        print(j,k,flush=True)
        guess = 2*k-complex(*[rows[-1][1],-rows[-1][2]]) if rows else k+.55-.13j
        row = [j,k.real,-k.imag]
        if j.is_integer():
            fine = problem(sol,j,True)
            z = locate(fine,k)
            circle = z+.12*np.exp(2j*np.pi*np.arange(32)/32)
            stat = count(fine,circle)
            cycles = -z.real/(2*np.pi*z.imag)
            row += [z.real,-z.imag,abs(z-k),*stat,cycles,np.exp(-1/cycles),
                    concentration(sol,j,z,fine)]
            print(*row,flush=True)
            assert stat[0]==1 and stat[2]<1 and abs(z-k)<.002
        rows.append(row)
    base.save(out,'track','j coarse_omega coarse_gamma omega gamma change count min_det max_arg cycles retention core',
              [row+['']*(12-len(row)) for row in rows])


if __name__=='__main__':
    run(Path(sys.argv[1]))
