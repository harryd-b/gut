"""Phase 129. Simulated controlled-order readout. No experimental data."""
from itertools import combinations
import numpy as np
from pathlib import Path
import csv
import sys

pairs = list(combinations(range(6),2))
known = pairs[:-1]


def op(v,p):
    z = np.diag(np.exp(2j*np.pi*np.arange(p)/p))
    x = np.roll(np.eye(p),1,axis=0)
    a = np.ones((1,1))
    for i,j in np.asarray(v).reshape(-1,2):
        a = np.kron(a,np.linalg.matrix_power(z,int(i)) @ np.linalg.matrix_power(x,int(j)))
    return a


def read(v,p,rng):
    ops = [op(a,p) for a in v]
    state = rng.normal(size=len(ops[0])) + 1j*rng.normal(size=len(ops[0]))
    state /= np.linalg.norm(state)
    out = []
    for i,j in pairs:
        u,w = ops[i],ops[j]
        out.append(np.vdot(w@u@state,u@w@state))
    assert np.allclose(np.abs(out),1)
    return np.array(out)


def decode(z,p):
    return np.rint(np.angle(z)*p/(2*np.pi)).astype(int)%p


def predict(values,p):
    assert len(values)==14
    k = np.zeros((6,6),dtype=int)
    for (i,j),a in zip(known,values):
        k[i,j],k[j,i] = a,-a
    a = np.c_[k[:4,:4],k[:4,5]]%p
    for i in range(4):
        js = np.flatnonzero(a[i:,i])
        if not len(js):
            return None
        j = i+js[0]
        a[[i,j]] = a[[j,i]]
        a[i] = a[i]*pow(int(a[i,i]),-1,p)%p
        for j in range(4):
            if i!=j:
                a[j] = (a[j]-a[j,i]*a[i])%p
    return int(-k[:4,4]@a[:,4]%p)


def main():
    rng = np.random.default_rng(129)
    root = Path(__file__).resolve().parents[1]
    with np.load(root/"data/phase126/geo126long/O.npz") as d:
        v = d["readings"][:12]@d["omega"]
    # Commit to first four and every unordered pair of remaining eight.
    assert abs(round(np.linalg.det(v[:4])))==1
    rows = []
    for j,l in combinations(range(4,12),2):
        six = v[[0,1,2,3,j,l]]
        phases = read(six,3,rng)
        a = decode(phases,3)
        pred = predict(a[:-1],3)
        assert pred == a[-1]
        rows.append([j+1,l+1,*a[:-1],pred,a[-1]])
    print("held out:",len(rows),"residue counts:",np.bincount([r[-1] for r in rows],minlength=3))
    # A third handle invisible to probes adds one to the last pairing.
    base = v[:6]
    ext = np.pad(base,((0,0),(0,2)))
    ext[4,4]=ext[5,5]=1
    z = read(ext,3,rng)
    assert np.allclose(z[:-1],read(base,3,rng)[:-1])
    assert (decode(z,3)[-1]-predict(decode(z,3)[:-1],3))%3==1
    singular = base.copy()
    singular[0] *= 3
    assert predict(decode(read(singular,3,rng),3)[:-1],3) is None
    assert np.allclose(read(base,2,rng),read(base,2,rng).conj())
    shifted = base.copy()
    shifted[4] += 3*base[0]
    assert np.allclose(read(shifted,3,rng),read(base,3,rng))
    print("third handle, singular probes, sign and alias controls passed")
    # Independent binomial shot noise per X and Y expectation, no hardware model.
    phases = np.array([np.exp(2j*np.pi*np.array(r[2:16])/3) for r in rows])
    for shots in [4,8,16,32,64]:
        def measure(m):
            return 2*rng.binomial(shots,np.clip((1+m)/2,0,1),size=(100,*m.shape))/shots-1
        obs = measure(phases.real)+1j*measure(phases.imag)
        counts = dict(correct=0,wrong=0,abstain=0)
        for batch in obs:
            for y,r in zip(batch,rows):
                # Abstain on a zero visibility estimate or exact nearest-root tie.
                dist = np.sort(abs(y[:,None]-np.exp(2j*np.pi*np.arange(3)/3)),axis=1)
                pr = None if np.any(dist[:,1]-dist[:,0]<1e-10) else predict(decode(y,3),3)
                counts["abstain" if pr is None else "correct" if pr==r[-1] else "wrong"]+=1
        print(shots,counts)
    if len(sys.argv)>1:
        with open(sys.argv[1],"w",newline="") as f:
            w = csv.writer(f,lineterminator="\n")
            w.writerow(["carrier5","carrier6"]+[f"k{i+1}{j+1}" for i,j in known]+["prediction","held_out"])
            w.writerows(rows)


if __name__=="__main__":
    main()
