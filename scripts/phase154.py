"""Run from repository root with the Phase 153 solver."""
import csv
from collections import Counter
import importlib
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.optimize import minimize_scalar

solve = importlib.import_module("phase153").solve


def read(name):
    with Path(name).open() as f:
        return list(csv.DictReader(f))


def write(out, name, rows):
    with (out / (name + ".csv")).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def rotate(sol, original, step):
    r = np.linspace(1e-5, 150, round(150/step)+1)
    m, b, f, d = sol.sol(r)
    j = np.exp(-b)*f/np.sqrt(1-2*m/r)
    k = d*d+j*j
    I = cumulative_simpson(r*k, x=r, initial=0)
    weight = r*r*np.exp(I-I[-1])/2
    integral = simpson(weight*f*f, x=r)
    baseline = simpson(weight*(k+f*f), x=r)
    if abs(baseline-original["M"]) >= 1e-6:
        raise ValueError("ADM reconstruction")
    rows = []
    for ratio in (0, 1, 2):
        for angle in (0, -.01, .01, -.1, .1):
            c, s = np.cos(angle), np.sin(angle)
            source = weight*(k+(c*c+(ratio*s)**2)*f*f)
            energy = simpson(source, x=r)
            mass = cumulative_simpson(source, x=r, initial=0)*np.exp(I[-1]-I)
            number = simpson(r*r*((c*f)*(c*j)+(s*f)*(s*j)), x=r)
            curvature = 2*(ratio**2-1)*integral
            delta = energy-baseline
            if (max(2*mass/r) >= 1 or abs(number-.62)>1e-6 or
                    abs(delta-curvature*s*s/2)>1e-10):
                raise ValueError("rotation check")
            rows.append(dict(a=original["a"],step=step,ratio=ratio,angle=angle,
                             N=number,M=energy,delta=delta,curvature=curvature,
                             max_compactness=max(2*mass/r)))
    return rows


def branch(R,tol,matches):
    prev = None
    samples = {}
    for a in sorted([.02,.03,.04,.06,.08,.10,.12,.14,.20,.24,.27,.32,.36,.4]+matches):
        prev, row = solve(a,R,tol,prev)
        samples[a] = (prev,row)
    def objective(a):
        return -solve(a,R,tol,samples[.27][0])[1]["N"]
    res = minimize_scalar(objective,bounds=(.24,.30),method="bounded",
                          options={"xatol":1e-7})
    if not res.success or not .26 < res.x < .28:
        raise ValueError(res)
    return dict(R=R,tol=tol,a=res.x,Nmax=-res.fun),samples


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    matches = [float(x["a"]) for x in read("data/phase153/fixed.csv") if x["R"]=="150"]
    low,_ = branch(100,1e-6,[])
    high,samples = branch(150,1e-8,matches)
    print(low,high)
    write(out,"turn",[low,high])
    rotations = []
    for a in matches:
        coarse,fine = [rotate(*samples[a],h) for h in (.02,.005)]
        for x,y in zip(coarse,fine):
            if y["curvature"] and abs(x["curvature"]/y["curvature"]-1)>.001:
                raise ValueError("curvature convergence")
        rotations.extend(coarse+fine)
        print(a,[(r["ratio"],r["curvature"],r["delta"]) for r in fine if r["angle"]==.1])
    write(out,"rotation",rotations)
    levels = [x for x in read("data/phase141_levels.csv") if int(x["rank"])<=4]
    ref = next(x for x in levels if x["shape"]=="O" and x["rank"]=="1")
    beta = .62/float(ref["lambda"])
    limit = high["Nmax"]
    err = max(1e-7,3*abs(limit-low["Nmax"]))
    rows = []
    for x in levels:
        lam = float(x["lambda"])
        d = 3*float(x["resolution"])
        n = beta*lam
        for L in (.1,1,10):
            G = L**2
            if not np.isclose(G*beta*(np.sqrt(lam)/L)**2,n,rtol=1e-13,atol=0):
                raise ValueError("units")
        state = ("below" if n+beta*d < limit-err else
                 "above" if n-beta*d > limit+err else "unresolved")
        rows.append(dict(shape=x["shape"],rank=int(x["rank"]),parity=x["parity"],
                         lam=lam,muL=np.sqrt(lam),N=n,Nerr=beta*d,state=state,
                         beta_min=(limit-err)/(lam+d),beta_max=(limit+err)/(lam-d)))
    if len(rows)!=52:
        raise ValueError("input size")
    print("beta",beta,"cutoff",limit/beta, Counter((r["rank"],r["state"]) for r in rows))
    for shape in sorted(set(r["shape"] for r in rows)):
        print(shape, [r["state"] for r in rows if r["shape"]==shape])
    for i in (3,4):
        subset=[r for r in rows if r["rank"]==i]
        print(i,min(r["beta_min"] for r in subset),max(r["beta_max"] for r in subset))
    write(out,"modes",rows)


if __name__=="__main__":
    main(Path(sys.argv[1]))
