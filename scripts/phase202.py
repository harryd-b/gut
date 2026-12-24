"""Matched soft/hard response and finite-width probes in the Phase 201 box."""
from pathlib import Path
import sys
import numpy as np
from phase201 import Box,profile,base,direct,pair

scales = [(c,l) for c in (1.,2.,4.) for l in (0.,.05,.1,.2,.4,.8)]
widths = [np.inf,1.,2.,4.]


def legs(w):
    c,l = np.array(scales).T[:,:,None]
    g = np.exp(-(w/c)**2)
    hard = g*w**2/(w**2+l**2)
    return np.vstack([hard,g-hard])


def trim(modes):
    w,*vectors = modes
    keep = w<24  # largest omitted leg has weight below exp(-36)
    assert min(w)>0
    return (w[keep],*[v[:,keep] for v in vectors])


def calculate(sol,R,h):
    o = Box(sol,R,h)
    x = o.x
    probes = []
    for d in widths:
        y = (x/d)**2
        probes.append((x*x*np.exp(-y),2*x*(1-y)*np.exp(-y)))
    m = np.array([h*(o.rho@g) for g,_ in probes])
    assert abs(m[0]-o.m)<1e-12
    total = np.zeros((2*len(scales),1+len(widths)))
    def add(j,modes,axial):
        w = modes[0]
        di,dm = direct(o,j,modes,axial,probes)
        total[:] += (legs(w)**2/(2*w))@np.column_stack([di,*dm])
    axes = {k:trim(o.axial(k)) for k in (1,3)}
    for k,axis in axes.items():
        add(k,axis,True)
    low = []
    for j in (0,2,4):
        polar = trim(o.polar(j,j==4))
        add(j,polar,False)
        w = polar[0]
        low.append(w[0])
        for k,axis in axes.items():
            if abs(j-k)!=1:
                continue
            nu = axis[0]
            T,Q = pair(o,j,k,polar,axis,probes)
            kernel = T/(2*(w[:,None]+nu))
            a,b = legs(w),legs(nu)
            for col,v in enumerate([T,*Q]):
                total[:,col] -= ((a@(kernel*v))*b).sum(axis=1)
    hard,soft = np.split(total,2)
    rows = []
    for i,(cut,lam) in enumerate(scales):
        full = hard[scales.index((cut,0.))]
        mixed = full-hard[i]-soft[i]
        for j,d in enumerate(widths):
            di,dm = hard[i,[0,j+1]]
            rows.append([R,h,cut,lam,d,o.I,m[j],di,soft[i,0],mixed[0],dm,
                         dm/o.I-m[j]*di/o.I**2])
    return rows,[R,h,*o.orientation,axes[1][0][0],axes[3][0][0],*low]


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    old = np.genfromtxt(Path(__file__).resolve().parents[1]/'data/phase201/response.csv',
                        names=True,delimiter=',')
    rows,low = [],[]
    for R,h in [(16,.1),(32,.1),(64,.1),(128,.1),(16,.05),(32,.05),(64,.05)]:
        block,freq = calculate(sol,R,h)
        for row in block:
            if row[3]==0 and np.isinf(row[4]) and R<=64:
                ref = old[(old['radius']==R)&(old['h']==h)&(old['max_orbital']==3)&
                          (old['cutoff']==row[2])][0]
                np.testing.assert_allclose([row[7],*row[-2:]],
                    [ref['inertia'],ref['dipole'],ref['correction']],atol=1e-8,rtol=1e-7)
        print(R,h,[round(float(r[7]),6) for r in block if r[2]==2 and np.isinf(r[4])],flush=True)
        rows.extend(block)
        low.append(freq)
    base.save(out,'filters','R h upper lower width I m hard soft mixed rate spin',rows)
    base.save(out,'frequencies','R h orientation overlap axial1 axial3 polar0 polar2 polar4',low)


if __name__=='__main__':
    run(Path(sys.argv[1]))
