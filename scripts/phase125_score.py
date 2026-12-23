"""Score the frozen estimator against independently computed symmetry targets."""
from pathlib import Path
import numpy as np
from phase125_estimate import estimate
from itertools import product


def minimum(g):
    # Integral shortest squared norm. Exclude all omitted vectors by an eigenvalue bound.
    step = 3
    v = np.array(list(product(range(-step,step+1),repeat=4)))
    v = v[np.any(v,axis=1)]
    a = ((v@g)*v).sum(axis=1).min()
    assert np.linalg.eigvalsh(g).min()*(step+1)**2 > a
    return a


def reference(sides):
    # Cyclic axes with opposite directions identified. Restrict to covectors
    # annihilating the relation, in the common integral symplectic probe basis.
    m = sides//2
    upper = np.triu(np.ones((m,m)),1)
    o = upper-upper.T
    val, vec = np.linalg.eigh(-o@o)
    mask = val > 1e-9
    G = (vec[:,mask]/np.sqrt(val[mask])) @ vec[:,mask].T
    t = np.eye(4)
    if m == 5:
        t = np.vstack([t,[-1,1,-1,1]])
    q = np.array([[1,0,-1,-1],[0,1,1,1],[0,0,1,0],[0,0,0,1]])
    target = q @ t.T @ G @ t @ q.T
    omega = np.kron(np.eye(2),[[0,1],[-1,0]])
    assert np.allclose(target @ omega @ target,omega)
    return target


def canonical(data):
    v = data["readings"]
    return sorted((int(i),min(tuple(x),tuple(-x))) for i,x in zip(data["blocks"],v))


def test(data, sides, repeats=100):
    assert set(data.keys()) == {"omega","readings","blocks"}
    omega, r, b = (data[k] for k in ("omega","readings","blocks"))
    n = len(b)
    target, other = reference(sides), reference(18-sides)
    own, alt = minimum(target), minimum(other)
    print("Basis-independent minima",own,alt)
    norm = np.linalg.norm
    print("sides",sides,"relative target distance",norm(other-target)/norm(target))
    def score(mask):
        estimates = estimate(omega,r[mask],b[mask])
        result = [norm(estimates[k]-target)/norm(target) for k in ("median","moment","projected")]
        m = minimum(estimates["projected"])
        result += [float(norm(estimates["projected"]-target)<norm(estimates["projected"]-other)),
                   float(np.linalg.eigvalsh(estimates["median"]).min() > 1e-9),
                   float(abs(m-own)<abs(m-alt))]
        return np.array(result)
    print("n median moment projected nearest medianSPD nearestMinimum")
    for j in (100,300,1000,3000,n):
        keep = b <= b[j-1]
        print(keep.sum(),score(keep))
    for name, fraction in [("random",.5),("random",.1),("biased",.5)]:
        rng = np.random.default_rng(125)
        stats = []
        for _ in range(repeats):
            # Match sample size, downweight nonzero first-probe intersections 8:1.
            p = np.where(r[:,0]==0,8.,1.) if name=="biased" else np.ones(n)
            mask = np.zeros(n,dtype=bool)
            mask[rng.choice(n,round(fraction*n),replace=False,p=p/p.sum())] = True
            stats.append(score(mask))
        s = np.array(stats)
        print(name,fraction,"median errors",np.median(s[:,:3],axis=0),
              "projected p90",np.quantile(s[:,2],.9),"nearest, SPD, nearestMinimum",s[:,3:].sum(axis=0))


if __name__ == "__main__":
    import sys
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"data"/"phase125"
    np.set_printoptions(precision=6,suppress=True)
    for key,sides in (("A",8),("B",10)):
        with np.load(root/(key+"max.npz")) as data:
            full = canonical(data)
            for suffix in (("125","extra") if len(sys.argv)>1 else ()):
                with np.load(root/(key+suffix+".npz")) as other:
                    short = canonical(other)
                    assert short == full[:len(short)]
                    if suffix=="extra":
                        assert len(short)==len(full)
            if len(sys.argv)>1:
                print("prefix and expanded search agree",key)
            test(data, sides)
