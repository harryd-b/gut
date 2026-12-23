"""Supplementary constrained ADM energy variations at fixed radial number."""
import csv
import importlib
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson, simpson

solve = importlib.import_module('phase153').solve


def test(sol, R, step, eps):
    x = np.linspace(1e-5, R, round(R/step)+1)
    m, b, f, d = sol.sol(x)
    j = np.exp(-b)*f/np.sqrt(1-2*m/x)

    def energy(u, v):
        s, c = np.exp(u), np.exp(v)
        k = (j/c)**2+(c*d/s)**2
        B = x*k/s
        A = x*x*(k+(c*f)**2)/2
        I = cumulative_simpson(B, x=x, initial=0)
        return simpson(A*np.exp(I-I[-1]), x=x)

    e = energy(0,0)
    p, q, t, w = [energy(*z) for z in [(eps,0),(-eps,0),(0,eps),(0,-eps)]]
    cross = sum(i*l*energy(i*eps,l*eps) for i in (-1,1) for l in (-1,1))/4
    H = np.array([[p+q-2*e,cross],[cross,t+w-2*e]])/eps**2
    grad = np.hypot(p-q,t-w)/(2*eps)
    vals, vecs = np.linalg.eigh(H)
    return [step,eps,e,e-m[-1],grad,*vals,*vecs[:,0]]


out = Path(sys.argv[1])
with (out/'fixed.csv').open() as fh:
    matches = [float(r['a']) for r in csv.DictReader(fh) if int(r['R'])==150]
rows = []
prev = None
for a in [.02,.03,.04,.06,.08,.10,.12,.14,matches[0],.20,.24,.28,.32,.36,.4,matches[1]]:
    prev, _ = solve(a,150,1e-8,prev)
    if a in matches:
        for step in (.02,.005):
            for eps in (.01,.003,.001):
                rows.append([a,*test(prev,150,step,eps)])
        print(rows[-1])
with (out/'variation.csv').open('w',newline='') as fh:
    writer = csv.writer(fh,lineterminator='\n')
    writer.writerow('a step eps mass offset gradient eig_min eig_max dir_u dir_v'.split())
    writer.writerows(rows)
