"""Compare saved genus-two catalogues and generate regular higher-genus controls."""
import csv
from itertools import combinations, product
from pathlib import Path
import numpy as np
from phase125_generate import generate

ROOT = Path(__file__).resolve().parents[1]


def canonical(x):
    return min(tuple(x),tuple(-x))


def datasets():
    for path in sorted((ROOT/"data/phase126/geo126long").glob("*.npz")):
        with np.load(path) as d:
            yield path.stem, d["readings"].astype(int), d["blocks"], d["omega"]
    with np.load(ROOT/"data/phase125/Bmax.npz") as d:
        yield "D", d["readings"].astype(int), d["blocks"], d["omega"]


def onset(r,b,need):
    levels = {}
    for row,k in zip(r,b):
        if not np.any(row):
            continue
        key = canonical(row)
        levels.setdefault(key,set()).add(k)
        if len(levels[key]) >= need:
            return int(k+1),int(np.searchsorted(b,k,side="right"))
    raise ValueError("not seen")


def geometry(g):
    n = 4*g
    c = 1/np.tan(np.pi/n)
    z = np.sqrt(c*c-1)*np.exp(2j*np.pi*np.arange(n)/n)
    u = np.eye(2*g,dtype=np.int16)
    return np.full(n,c),c*c,z,np.vstack([u,-u])


def higher(g,extra):
    # Obtain conjugacy representatives via the phase 125 code, with generator
    # coordinates retained rather than projected to the four genus-two probes.
    d,l = generate(4*g,7.2,extra,geometry(g),raw=True)
    r = d["readings"].astype(int)
    u = np.triu(np.ones((2*g,2*g),int),1)
    return r,d["blocks"],u-u.T


def run():
    samples = {key:(r,b,o) for key,r,b,o in datasets()}
    for g in (3,4):
        r,b,o = higher(g,1)
        r2,b2,_ = higher(g,1.09)
        assert sorted((i,canonical(v)) for i,v in zip(b,r))==sorted((i,canonical(v)) for i,v in zip(b2,r2))
        samples["g"+str(g)] = (r,b,o)
    base = sorted(map(canonical,samples["O"][0][:12]))
    rows = []
    for name,(r,b,o) in samples.items():
        # In the genus-two symplectic probe frame I = R Ω R^T. Higher
        # genera use the original generator cycles and their own intersection.
        k = np.searchsorted(b,b[11],side="right")
        a = r[:k]
        j = a@o@a.T
        assert np.array_equal(j,-j.T)
        assert np.linalg.matrix_rank(j)<=len(o)
        res = [name,len(o)//2,len(r),int((b==0).sum()),k,int(b[11]+1),
               int(np.linalg.matrix_rank(j)),np.count_nonzero(j)//2,int(abs(j).max())]
        if name not in ("D","g3","g4"):
            assert k==12 and sorted(map(canonical,a))==base
            assert np.all(abs(j).sum(axis=1)==6) and np.array_equal(j@j@j,-18*j)
            missing = np.array(sorted(set(product((0,1),repeat=4))-set(map(tuple,a%2))))
            assert len(missing)==4 and not (missing@o@missing.T%2).any()
            H = set(map(tuple,missing))
            assert all(tuple((x+y)%2) in H for x in missing for y in missing)
            assert len(set(map(tuple,a%2)))==12
            groups = {tuple(sorted(tuple((x+y)%2) for y in missing)) for x in a}
            assert len(groups)==3 and all(len(c)==4 for c in groups)
        if len(o)==4:
            res.extend([*onset(r,b,2),*onset(r,b,3)])
        else:
            res.extend([""]*4)
        rows.append(res)
        print(*res)
    return rows


if __name__=="__main__":
    import sys
    rows = run()
    if len(sys.argv)>1:
        with open(sys.argv[1],"w",newline="") as f:
            w=csv.writer(f,lineterminator="\n")
            w.writerow("key genus total shortest through12 blocks rank edges max_abs first_pair_block pair_prefix first_triple_block triple_prefix".split())
            w.writerows(rows)
