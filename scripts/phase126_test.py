"""Benchmark Hodge estimators. Run from repo with data/phase126 or supply folder."""
from pathlib import Path
import sys, csv
import numpy as np
from phase125_estimate import estimate, compatible
from phase125_score import reference, canonical
from phase126_shapes import shapes


def recon(o,r):
    base = estimate(o,r,np.arange(len(r)))
    if "projected" in base:
        x = r @ np.linalg.inv(o).T
        x = x[np.any(x!=0,axis=1)]
        s = x.T @ x / len(x)
        for _ in range(5):
            d = np.sum((x @ np.linalg.inv(s))*x,axis=1)
            s = (x.T/d) @ x * 4/len(x)
        base["direction"] = compatible(s,-np.linalg.inv(o))
    return [base.get(k) for k in ("projected","direction","median")]


def errors(g,truth,inv):
    if g is None or np.linalg.eigvalsh(g).min() <= 1e-10:
        return [np.inf,np.inf]
    relative = np.linalg.norm(g-truth)/np.linalg.norm(truth)
    ratios = np.linalg.eigvalsh(inv @ g @ inv.T)
    return [relative, np.linalg.norm(np.log(ratios))/2]


def experiment(data,t,case,n,trials=100):
    rng = np.random.default_rng(126)
    o,r,b = (data[k] for k in ("omega","readings","blocks"))
    inv = np.linalg.inv(np.linalg.cholesky(t))
    depth = n if case in ("budget","block","noise") else 1800
    lo,hi = np.searchsorted(b,b[depth-1]),np.searchsorted(b,b[depth-1],side="right")
    if case=="block":
        n = hi
    if case=="block" or (case=="budget" and depth==hi):
        trials = 1
    out = []
    for _ in range(trials):
        rows = r[:hi] if case=="block" else np.vstack([r[:lo],rng.permutation(r[lo:hi])[:depth-lo]])
        if case in ("loss","bias"):
            weights = np.where(rows[:,0]==0,8.,1.) if case=="bias" else np.ones(len(rows))
            rows = rows[rng.choice(len(rows),n,replace=False,p=weights/weights.sum())]
        if case=="noise":
            i = rng.choice(n,round(.05*n),replace=False)
            rows[i,rng.integers(0,4,len(i))] += rng.choice([-1,1],len(i))
        out.append([errors(g,t,inv) for g in recon(o,rows)])
    a = np.stack(out)
    for j,method in enumerate(("moment","direction","median")):
        vals = np.sort(a[:,j,:],axis=0)
        yield [case,depth,n,method,trials,*vals[trials//2],
               vals[int(.9*trials),0],np.mean(vals[:,0]<=.05)]


def verify(root):
    for name,_ in shapes():
        with np.load(root/"geo126long"/(name+".npz")) as big:
            full = canonical(big)
            for sub in ("geo126","geo126extra"):
                with np.load(root/sub/(name+".npz")) as other:
                    small = canonical(other)
                    assert small == full[:len(small)]
                    if sub=="geo126":
                        count = len(small)
                    assert len(small)==count
            if name=="O":
                with np.load(Path(__file__).resolve().parents[1]/"data/phase125/Amax.npz") as orig:
                    assert full == canonical(orig)[:len(full)]
            print(name,len(full),"verified",flush=True)


if __name__=="__main__":
    root = Path(sys.argv[1])
    if "--verify" in sys.argv:
        verify(root)
    refs = np.load(root/"ref126.npz")
    with open(root/"scores126.csv","w",newline="") as f:
        w = csv.writer(f,lineterminator="\n")
        w.writerow("surface case depth n method trials relative logRMS p90 fraction5".split())
        for name in ["O","D"]+[k for k,d in shapes() if k!="O"]:
            print(name,flush=True)
            path = root/"geo126long"/(name+".npz")
            if name=="D":
                path = Path(__file__).resolve().parents[1]/"data/phase125/Bmax.npz"
            t = reference(10) if name=="D" else refs[name]
            with np.load(path) as file:
                data = dict(file)
            for case in ("budget","block","loss","bias","noise"):
                sizes = {"loss":[180,900],"bias":[900],"noise":[900]}.get(
                    case,[4,5,6,7,8,9,10,11,12,24,48,100,200,500,1000,1800,3000,6000])
                for n in sizes:
                    for row in experiment(data,t,case,n):
                        w.writerow([name]+row)
