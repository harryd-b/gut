"""Overlap and energy tests on the Phase 185 radial lattice."""
from pathlib import Path
from itertools import product, combinations
import sys
import numpy as np
from numpy.linalg import norm
import pandas as pd
from scipy.sparse import diags
from phase185_controls import profile, lattice, potential, gaussian


def save(out, name, columns, rows):
    pd.DataFrame(rows, columns=columns.split()).to_csv(
        out/(name+'.csv'), index=False, float_format='%.12g', lineterminator='\n')


def flux(A, D, split, extra):
    # Left energy = (p^T P p + q^T L q)/2. Each row of the output is
    # a coefficient forbidden in a current carried by the two edge sites.
    n = len(D)
    left = np.zeros_like(D)
    for i in range(n-1):
        left[i,i] = 1
        L = (left@D+D@left)/2
        if split:
            L[i,i] += D[i,i+1]/2
            L[i+1,i+1] -= D[i,i+1]/2
        T = A@L-left@D@A
        if D[i,i+1] != 0:
            edge = slice(max(0,i-extra),i+2+extra)
            T[edge,edge] = 0
        yield T.ravel()


def rank_tests(sol, out):
    rows = []
    for n, free, cut in product((8, 16, 32), (1, 0), (0, 1)):
        h = 4/(n+1)
        x = h*np.arange(1,n+1)
        off = -np.ones(n-1)
        if cut:
            off[n//2-1] = 0
        D = np.diag(2+h*h*potential(sol,x,free))+np.diag(off,1)+np.diag(off,-1)
        lam, U = np.linalg.eigh(D)
        assert np.min(np.diff(lam)) > 1e-10 and lam[0] > 0
        # Columns are arbitrary mode multipliers. Unit rates here mean A=I.
        modes = np.einsum('ik,jk->kij', U, U)
        # Pad to retain the structural null vector in the economy SVD.
        tests = {'adjacent': np.array([np.r_[np.diag(A,1),0.] for A in modes]).T,
                 'disjoint': modes[:,*np.triu_indices(n,1)].T}
        for split,extra in product((0,1), repeat=2):
            name = ('spring' if split else 'matrix')+('_wide' if extra else '')
            tests[name] = np.column_stack(
                [np.concatenate(list(flux(A,D,split,extra))) for A in modes])
        for name, M in tests.items():
            _, s, V = np.linalg.svd(M, full_matrices=False)
            rank = sum(s > s[0]*1e-10)
            defect = norm(M@np.ones(n))/norm(M)
            assert defect < 1e-8
            if name.endswith('_wide'):
                assert n-rank >= 2*(1+cut)
                assert norm(M@(1+lam/h**2))/norm(M)/norm(1+lam/h**2) < 1e-8
            elif name != 'adjacent':
                assert n-rank == 1+cut
            reconstruction = np.nan
            if not cut and rank == n-1:
                a = V[-1]/V[-1].mean()
                reconstruction = max(abs(a-1))
                if name != 'adjacent':
                    assert reconstruction < 1e-8
            def violation(a):
                return norm(M@a)/(norm(M)*norm(a))
            rows.append([n,free,cut,name,n-rank,s[rank-1]/s[0],s[rank]/s[0],
                         defect,violation(np.sqrt(lam)),violation(1+lam/h**2),reconstruction])
    save(out,'rank','n free cut test nullity gap floor defect squared polynomial reconstruction',rows)


def independent(sol, x, h, free, P, t):
    # Advance q by a time-symmetric cosine recurrence in position space.
    # Include the Dirichlet walls through the missing end neighbours.
    dt = t[1]-t[0]
    D = diags([-1.,2+h*h*potential(sol,x,free),-1.],[-1,0,1],shape=(len(x),len(x)))
    rate = 1/np.dot(P[:,0],P[:,0])
    L = (-(dt*rate/h)**2*D).tocsr()
    before = np.zeros_like(P)
    term = P*dt*rate
    q = term.copy()
    for k in range(2,19,2):
        term = (L@term)/(k*(k+1))
        q += term
    result = [P.T@before, P.T@q]
    for _ in t[2:]:
        term = q
        after = 2*q-before
        for k in range(2,19,2):
            term = (L@term)/(k*(k-1))
            after += 2*term
        before, q = q, after
        result.append(P.T@q)
    return np.array(result)


def overlap(w, F, t, rate):
    # Each regional record includes the influence of all external modes.
    curves = []
    for start in (0,1):
        f = F[:, start:start+3]
        coeff = f[:, :, None]*f[:, None, :]/w[:,None,None]
        r = (np.sin(np.outer(t, rate))@coeff.reshape(len(w),9)).reshape(-1,3,3)
        curves.append(r[:,1-start:3-start,1-start:3-start])
    return norm(curves[0]-curves[1])/norm(curves[0])


def modular(w, F, t):
    slopes, curves = [], []
    for start in (0,1):
        G,S,e,_,_ = gaussian(w,F[:,start:start+3])
        v = S[1-start:3-start]
        a = (v*e)@v.T
        slopes.append(a)
        curves.append(np.sin(np.outer(t/a[0,0], e))@
                      (v[:,None,:]*v[None,:,:]).reshape(4,-1).T)
    a,b = slopes
    scale = np.sum(a*b)/np.sum(b*b)
    return norm(a-scale*b)/norm(a), norm(curves[0]-curves[1])/norm(curves[0])


def waves(sol, out):
    rows, comparisons = [], []
    t = np.linspace(0, 2.5, 1001)
    i,j = np.array(list(combinations(range(4),2))).T
    for h,wall,free in product((.02,.01,.005),(12,18),(1,0)):
        x,w,U,P = lattice(sol,h,wall,free)
        propagated = independent(sol,x,h,free,P,t)
        for b,width in enumerate((.2,.15)):
            F = U.T@P[:,4*b:4*b+4]
            slope,curve = modular(w,F,t)
            weights = F[:,i]*F[:,j]/w[:,None]
            physical = np.sin(np.outer(t,w))@weights
            for name,a in [('wave',np.ones_like(w)),('squared',w),
                           ('polynomial',1+w**2)]:
                # The two alternatives receive their own single inner calibration.
                if name != 'wave':
                    a = a/np.dot(F[:,0]**2,a)
                rate = w*a
                agreement = overlap(w,F,t[::10],rate)
                assert agreement < 1e-8
                predicted = (propagated[:,4*b+i,4*b+j] if name == 'wave'
                             else np.sin(np.outer(t,rate))@weights)
                err = norm(predicted-physical,axis=0)/norm(physical,axis=0)
                if name == 'wave':
                    assert err.max() < 1e-8
                # Relative size of the first off-diagonal velocity block.
                off = np.sum(U[1:]*U[:-1]*a,axis=1)
                rows.append([h,wall,free,width,name,slope,curve,agreement,
                             norm(off)/norm(a),err.min(),err.max()])
                for p,q,d in zip(i,j,err):
                    comparisons.append([h,wall,free,width,name,p,q,d])
    save(out,'overlap','h wall free width law modular_slope modular_curve shared adjacent error_min error_max',rows)
    save(out,'waves','h wall free width law i j error',comparisons)


if __name__ == '__main__':
    dest = Path(sys.argv[1])
    dest.mkdir(exist_ok=True,parents=True)
    solution = profile()
    rank_tests(solution,dest)
    waves(solution,dest)
