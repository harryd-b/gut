"""Local continuation and finite-radius power split in three open waves."""
import sys
from pathlib import Path
import numpy as np
from phase179 import static, system, solve, rhs, propagate, locate, basis, orders, outgoing, base

J = 8
SEED = 4.015920939423798-.0008513351466505962j
HEADER = 'kappa omega gamma cycles P7 P9 PEM sigma total fraction7 fraction9 fractionEM mismatch'


def gauss(n):
    return ((np.arange(n)[:,None]+[.5-1/np.sqrt(12),.5+1/np.sqrt(12)])/n).ravel()


def segments(sol,c,fine):
    cut,join,end,angle,L,n = ((.004,.79,8.,.97,7.,2048) if fine else
                              (.008,.86,6.,.82,6.,1024))
    def real(left,right):
        h = np.log(right/left)
        y = np.log(left)+gauss(n)*h
        a,q = system(np.exp(y),sol.sol(y),c,J)
        return a,q,np.full(len(y),h/n)
    interior,exterior = real(cut,join),real(end,join)
    d = np.exp(1j*angle)
    field = solve(lambda t,u:d*rhs(end+d*t,u,c)/(end+d*t),(0,L),
                  sol.sol(np.log(end)),1e-12,True)
    t = L*(1-gauss(n//2))
    x = end+d*t
    a,q = system(x,field(t),c,J)
    ray = a,q,-L*d/x/(n//2)
    b = basis(J,-1)
    init = np.vstack((b,b*(orders(J)+1)))*cut**(orders(J)+1)
    def match(k):
        u = propagate(*interior,k)@init
        g = outgoing(J,np.array([k]),end+d*L)[0]
        g[3:] *= end+d*L
        g = propagate(*ray,k)@g*np.exp(1j*k*d*L)
        v = propagate(*exterior,k)@g
        return np.column_stack([u,-v]),g
    return match


def measure(sol,c,guess,fine):
    match = segments(sol,c,fine)
    ref = np.linalg.norm(match(guess)[0],axis=0)
    k,_ = locate(lambda z:np.linalg.det(match(z)[0]/ref),guess)
    A,g = match(k)
    coeff = np.linalg.svd(A/ref)[2][-1].conj()/ref
    mismatch = np.linalg.norm(A@coeff)/np.linalg.norm(A[:,:3]@coeff[:3])
    assert mismatch<1e-6 and abs(k-guess)<.05,(c,k,guess,mismatch)
    # x/B is a common positive factor in the canonical momenta at extraction.
    u,p = (basis(J,1).T@w for w in np.split(g@coeff[3:],2))
    flux = (1j*k*u*p.conj()).real
    share = flux/sum(flux)
    assert min(flux)>0
    total = -2*k.imag
    power = share*total
    return [c,k.real,-k.imag,k.real/(np.pi*total),*power,sum(power[:2]),total,*share,mismatch]


def background(c,fine):
    sol = None
    for k in np.linspace(0,c,25):
        sol = static(k,sol,fine)
    return sol


def run(out,fine):
    out.mkdir(exist_ok=True,parents=True)
    origin = background(.30,fine)
    center = measure(origin,.30,SEED,fine)
    assert abs(center[11]-.9427)<.001
    rows = [center]
    for direction in [-1,1]:
        prev = origin
        k = complex(center[1],-center[2])
        delta = -.015*direction
        for i in range(1,21):
            c = (600+direction*i)/2000
            prev = static(c,prev,fine)
            row = measure(prev,c,k+delta,fine)
            rows.append(row)
            z = complex(row[1],-row[2])
            delta,k = z-k,z
            print(*row[:9],flush=True)
    base.save(out,'fine' if fine else 'coarse',HEADER,sorted(rows))


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2]=='fine')
