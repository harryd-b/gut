"""Exact held-out E7 test. The predictor only sees probe and cross blocks."""
import csv
from fractions import Fraction
from itertools import combinations
import sys
import numpy as np
from phase127_shared import datasets, higher


def inverse(m):
    n = len(m)
    a = [[Fraction(int(x)) for x in row] +
         [Fraction(i == j) for j in range(n)] for i,row in enumerate(m)]
    for j in range(n):
        p = next((i for i in range(j,n) if a[i][j]),None)
        if p is None:
            return None
        a[p],a[j] = a[j],a[p]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return np.array([row[n:] for row in a],dtype=object)


def predict(probe,cross):
    # K = [[A,B],[-B.T,C]]. Rank equality requires C = -B.T A^-1 B.
    a = inverse(probe)
    assert a is not None
    return -cross.T.astype(object) @ a @ cross.astype(object)


def trial(name,r,blocks,o,g):
    # Include the complete block at row 48. Select probes by their own
    # mutual intersections; this is a consistency check, not sample complexity.
    n = int(np.searchsorted(blocks,blocks[47],side="right"))
    k = r[:n] @ o @ r[:n].T
    ids = []
    for _ in range(g):
        for i,j in combinations([x for x in range(n) if x not in ids],2):
            test = ids+[i,j]
            if inverse(k[np.ix_(test,test)]) is not None:
                ids = test
                break
        else:
            raise ValueError("rank too small")
    rest = [x for x in range(n) if x not in ids]
    got = predict(k[np.ix_(ids,ids)],k[np.ix_(ids,rest)])
    truth = k[np.ix_(rest,rest)]
    upper = np.triu_indices(len(rest),1)
    err = int(np.count_nonzero(got[upper] != truth[upper]))
    if 2*g == len(o):
        assert not err
        altered = truth.copy()
        altered[0,1] += 1
        altered[1,0] -= 1
        assert np.count_nonzero(got[upper] != altered[upper]) == 1
    else:
        assert err > 0
    return [name,len(o)//2,g,n,len(upper[0]),np.count_nonzero(truth[upper]),err]


if __name__ == "__main__":
    rows = [trial(key,r,b,o,2) for key,r,b,o in datasets()]
    for g in (3,4):
        r,b,o = higher(g,1)
        for guess in (g,2):
            rows.append(trial("g"+str(g),r,b,o,guess))
    for row in rows:
        print(*row)
    if len(sys.argv)>1:
        with open(sys.argv[1],"w",newline="") as f:
            w = csv.writer(f,lineterminator="\n")
            w.writerow("key genus assumed_genus rows withheld nonzero errors".split())
            w.writerows(rows)
