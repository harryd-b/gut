"""Bare directed crossing on the projective line, without sector charges."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save


def ends(M):
    values,v = np.linalg.eig(M)
    order = np.argsort(abs(values))
    assert min(abs(v[1]))>1e-10
    return v[0,order]/v[1,order]


def cross(a,b):
    # Intervals use increasing real orientation through infinity.
    def inside(x):
        return int(a[0]<x<a[1] if a[0]<a[1] else x>a[0] or x<a[1])
    return inside(b[0])-inside(b[1])


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    A = np.array([[5,2],[2,1]])
    B = np.array([[5,-2],[-2,1]])
    H = B@A
    inv = lambda M: np.array([[M[1,1],-M[0,1]],[-M[1,0],M[0,0]]])
    assert all(round(np.linalg.det(M))==1 for M in (A,B,H))
    move = lambda M: H@M@inv(H)
    rows = []
    for name,U,V in [('original',A,B),('exchange',B,A),('reverse1',inv(A),B),
                     ('reverse2',A,inv(B)),('reverse12',inv(A),inv(B)),
                     ('common_lift',move(A),move(B)),('other_lift',A,move(B))]:
        a,b = ends(U),ends(V)
        rows.append([name,*a,*b,cross(a,b)])
    s = rows[0][-1]
    assert abs(s)==1 and [r[-1] for r in rows]==[s,-s,-s,-s,s,s,0]
    save(out,'crossing','case a1 b1 a2 b2 crossing',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
