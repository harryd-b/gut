"""Static spherical mini boson stars. See phase153-results.md for conventions."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.integrate import solve_bvp, simpson
from scipy.optimize import brentq


def rhs(r, y):
    m, b, f, d = y
    h = 1-2*m/r
    w = np.exp(-2*b)
    rho = ((w+1)*f*f+h*d*d)/2
    dm = r*r*rho
    db = (m/r**2+r*(rho-f*f))/h
    dd = (1-w)*f/h - (2/r+db+(m/r**2-dm/r)/h)*d
    return np.array([dm, db, d, dd])


def solve(a, R, tol, previous):
    x = np.linspace(1e-5, R, int(R*8)+1)
    if previous is None:
        width = 1.8/np.sqrt(a)
        f = a*np.exp(-(x/width)**2)
        seed = [2*np.sqrt(a)*x**3/(width**3+x**3),
                a*(.65-1.6/np.sqrt(1+(x/width)**2)), f, -2*x*f/width**2]
    else:
        seed = previous.sol(x)
        seed[2:] *= a/seed[2,0]

    def bc(l, r):
        return [l[0], l[2]-a, l[3]-x[0]*(1-np.exp(-2*l[1]))*a/3, r[2]]

    sol = solve_bvp(rhs, bc, x, seed, tol=tol, max_nodes=40000)
    if not sol.success:
        raise RuntimeError((a, R, sol.message))
    r = np.linspace(x[0], R, int(R*400)+1)
    m, b, f, d = sol.sol(r)
    h = 1-2*m/r
    omega = np.sqrt(h[-1])*np.exp(-b[-1])
    number = simpson(r*r*np.exp(-b)*f*f/np.sqrt(h), x=r)
    radius = brentq(lambda z: sol.sol(z)[0]-.99*m[-1], x[0], R)
    if min(h) <= 0 or min(f) < -1e-7*a or not 0 < omega < 1:
        raise ValueError((a, min(h), min(f), omega))
    return sol, dict(a=a, R=R, omega=omega, M=m[-1], N=number, R99=radius,
                     binding=number-m[-1], compactness=max(1-h),
                     residual=max(sol.rms_residuals))


def scan(R, tol):
    sols, rows = [], []
    prev = None
    for i in range(1, 31):
        a = i/50
        if i == 2:
            prev, _ = solve(.03, R, tol, prev)
        prev, row = solve(a, R, tol, prev)
        sols.append(prev)
        rows.append(row)
    for i in range(1, len(rows)-1):
        left, mid, right = rows[i-1:i+2]
        if (right['N']-mid['N'])*(mid['N']-left['N']) > 0:
            mid['slope_error'] = (right['M']-left['M'])/(right['N']-left['N'])-mid['omega']
    peak = max(rows, key=lambda row: row['M'])
    print('peak', peak)
    if abs(peak['M']/.633-1) > .01:
        raise ValueError('peak')
    pairs = []
    for i, (l, r) in enumerate(zip(rows, rows[1:])):
        if (l['N']-.62)*(r['N']-.62) < 0:
            def at(a):
                return solve(a, R, tol, sols[i])[1]
            a = brentq(lambda a: at(a)['N']-.62, l['a'], r['a'], xtol=1e-10)
            row = at(a)
            if abs(row['N']-.62) > 1e-6:
                raise ValueError('number')
            pairs.append(row)
            print('match', row)
    if len(pairs) != 2:
        raise ValueError('missing number crossing')
    return rows, pairs


if __name__ == '__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    coarse = scan(100, 1e-6)
    fine = scan(150, 1e-8)
    for name, lo, hi in zip(('branch','fixed'), coarse, fine):
        for k in ('omega','M','N','R99'):
            err = max(abs(x[k]/y[k]-1) for x,y in zip(lo,hi))
            print(name, k, err)
            if err > .001:
                raise ValueError(k)
        with (out/(name+'.csv')).open('w', newline='') as file:
            writer = csv.DictWriter(file, list(lo[0])+(['slope_error'] if name=='branch' else []),
                                    lineterminator='\n')
            writer.writeheader()
            writer.writerows(lo+hi)
