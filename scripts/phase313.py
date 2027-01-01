"""Carrier access, quadratic relative entropy and warped long-wave response."""
import ast
import csv
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh, expm
from sympy import Matrix
from phase310 import enumerate_group
from phase311 import canon

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase313'
out.mkdir(parents=True,exist_ok=True)
tables = {name:[] for name in ('access','blocks','thermal','displacement','warp')}


def near(x,y):
    assert np.max(abs(np.asarray(x)-y)) < 1e-8, (x,y)


def distinguish(name,cross):
    n = len(cross)
    for mode in ('absolute','signed up to row reversal'):
        for k in range(1,n+1):
            good = []
            for chosen in combinations(range(n),k):
                sub = cross[:,chosen]
                keys = set(map(tuple,abs(sub))) if mode=='absolute' else set(map(canon,sub))
                if len(keys)==n:
                    good.append(chosen)
            if good:
                break
        tables['access'].append(dict(surface=name,mode=mode,minimum=k if good else None,
                                 solutions=len(good),example=good[0] if good else None))
    # Conditional coherent access. Stable partition under adjacency and diagonal filters.
    A = abs(cross)
    for k in range(1,n+1):
        good = []
        for chosen in combinations(range(n),k):
            B = np.ones((n,1),dtype=int)
            while True:
                # Refinement tests only block-constant reductions.
                labels = np.column_stack((B,A[:,chosen],A@B))
                _,index = np.unique(labels,axis=0,return_inverse=True)
                C = np.eye(index.max()+1,dtype=int)[index.ravel()]
                if C.shape[1]==B.shape[1]:
                    break
                B = C
            if B.shape[1]==n:
                good.append(chosen)
        if good:
            break
    tables['access'].append(dict(surface=name,mode='absolute plus neighbour counts',
                             minimum=k if good else None,solutions=len(good),
                             example=good[0] if good else None))


def rank_source(A):
    # For a diagonal mass and site zero, initial velocity is proportional to e0.
    v = Matrix.eye(A.rows)[:,0]
    cols = [v]
    for _ in range(1,A.rows):
        cols.append(A*cols[-1])
    return Matrix.hstack(*cols).rank()


def partitions(r,O):
    with (root/'data/phase312/quotients.csv').open() as f:
        rows = list(csv.DictReader(f))
    group = enumerate_group(r,O)
    lookup = {canon(x):i for i,x in enumerate(r)}
    for row in rows:
        block = ast.literal_eval(row['block'])
        parts = sorted({tuple(sorted(lookup[canon(g@r[i])] for i in block)) for g in group})
        B = np.array([[int(i in part) for part in parts] for i in range(len(r))])
        assert B.shape[1]==int(row['channels'])
        yield str(block),B


def thermal(name,L):
    n = len(L)
    # hbar=beta=1. A pin avoids the non-normalisable free zero oscillator.
    I = np.eye(n)
    for pin in (.5,1.):
        w2,U = np.linalg.eigh(L+pin**2*I)
        w = np.sqrt(w2)
        nu = .5/np.tanh(w/2)
        def entropy(v):
            m = v-.5
            return np.sum((1+m)*np.log1p(m)-m*np.log(m))
        for t in (.5,1.,2.):
            Q = (U*(nu/(t*w)))@U.T
            P = (U*(nu*t*w))@U.T
            # Reconstruct the kinetic coefficient from the two covariances.
            qdiag,pdiag = np.diag(U.T@Q@U),np.diag(U.T@P@U)
            gaps = 2*np.arctanh(.5/np.sqrt(qdiag*pdiag))
            near(gaps,w)
            near(gaps*np.sqrt(qdiag/pdiag),np.full(n,1/t))
            near(Q@P,(U*nu**2)@U.T)
            S = entropy(nu)
            local = entropy(np.sqrt(np.diag(Q)*np.diag(P)))
            tables['thermal'].append(dict(surface=name,pin=pin,t=t,entropy=S,
                sumSiteEntropy=local,areaOverG=4*S,collectiveInertia=n*t,
                unitVelocityCost=n*t/2,unitMomentumCost=n/(2*t),residue=1/(n*t)))


def displacement():
    # Thermal oscillator truncated only for an independent displacement check.
    for dim in (32,64):
        lower = np.diag(np.sqrt(np.arange(1,dim)),1)
        E = np.arange(dim)+.5
        weights = np.exp(-E)
        weights /= weights.sum()
        for t in (.5,1.,2.):
            X = (lower+lower.T)/np.sqrt(2*t)
            for test,dp in [('momentum',.4),('velocity',.4*t)]:
                U = expm(1j*dp*X)
                # Same spectrum before and after the unitary, so entropy cancels.
                cost = E@((abs(U)**2)@weights-weights)
                target = dp**2/(2*t)
                if dim==64:
                    near(cost,target)
                tables['displacement'].append(dict(dim=dim,t=t,test=test,
                    measured=cost,predicted=target,error=abs(cost-target)))


def warp(name,L,profiles,parts):
    n = len(L)
    I = np.eye(n)
    for label,lapse in profiles.items():
        # Keep the internal spring fixed to isolate the lapse dependence.
        T = np.diag(1/lapse)
        S = np.diag(lapse)
        Tsum,Ssum = np.trace(T),np.trace(S)
        speed = np.sqrt(Ssum/Tsum)
        phase = 1/(4*np.pi*np.sqrt(Tsum*Ssum))
        assert 4*np.pi*n*phase<=1+1e-12
        # Integer multiple of the free operator for the dyadic lapse profiles.
        op = 2*lapse[:,None]*L
        near(op,np.rint(op))
        rank = rank_source(Matrix(op.astype(int)))
        for k in (.01,.001):
            D = L+k*k*S
            cnum = np.sqrt(eigvalsh(D,T)[0])/k
            # Gauge-field control. Electrostatic gradients have the electric coefficient T.
            rnum = k*k*np.linalg.solve(L+k*k*T,I[0])[0]
            if k==.001:
                assert abs(cnum/speed-1)<.001 and abs(rnum*Tsum-1)<.001
                assert abs(rnum/(4*np.pi*cnum*phase)-1)<.001
            tables['warp'].append(dict(surface=name,profile=label,k=k,T=Tsum,S=Ssum,
                speed=speed,speedNum=cnum,staticResidue=1/Tsum,residueNum=rnum,
                phase=phase,relativeToFlat=4*np.pi*n*phase,localRankAtZero=rank))
        for key,B in parts:
            sizes = B.sum(axis=0)
            P = (B/sizes)@B.T
            # Static pole of a restricted action and kinetic sum survive even if dynamics leak.
            near(np.sum(B.T@T@B),Tsum)
            near(np.sum(B.T@S@B),Ssum)
            near(np.sum(B.T@L@B),0)
            near(np.sum(B.T@I[0]),1)
            # Compare constrained low-energy responses even when the subspace leaks.
            z = 1e-6
            cblock = np.sqrt(eigvalsh(B.T@(L+z*S)@B,B.T@T@B)[0]/z)
            rblock = z*B[0]@np.linalg.solve(B.T@(L+z*T)@B,B[0])
            assert abs(cblock/speed-1)<.001 and abs(rblock*Tsum-1)<.001
            naive = np.sum(np.sqrt(np.diag(B.T@T@B)*np.diag(B.T@S@B)))
            assert n-1e-9<=naive<=np.sqrt(Tsum*Ssum)+1e-9
            leak = max(np.linalg.norm((I-P)@np.linalg.solve(T,X@B)) for X in (L,S))
            A = np.diag(np.diag(L))-L
            lost = [j for j in range(n) if np.linalg.norm((I-P)@(A[:,j:j+1]*B))>1e-8]
            block_weight = np.diag(B.T@T@B)/Tsum
            fine = np.diag(T)/Tsum
            H = -sum(fine*np.log(fine))
            Hb = -sum(block_weight*np.log(block_weight))
            assert Hb<H
            tables['blocks'].append(dict(first=key,profile=label,m=len(sizes),
                nonPreservingProbes=len(lost),siteKickLostSquared=np.linalg.norm((I-P)@I[0])**2,
                closed=leak<1e-8,leak=leak,measureSum=sum(block_weight),
                fineShannon=H,blockShannon=Hb,blockSpeed=cblock,blockResidue=rblock,
                sumBlockNorms=naive,globalNorm=np.sqrt(Tsum*Ssum)))


def test(name):
    with np.load(root/f'data/phase125/{name}max.npz') as data:
        r = data['readings'][data['blocks']==0].astype(int)
        O = data['omega'].astype(int)
    cross = r@O@r.T
    A = abs(cross)
    L = np.diag(A.sum(axis=1))-A
    distinguish(name,cross)
    thermal(name,L)
    n = len(r)
    parts = list(partitions(r,O)) if name=='A' else []
    flat = np.ones(n)
    single = flat.copy()
    single[0] = .5
    half = flat.copy()
    half[:n//2] = .5
    profiles = dict(flat=flat,common=flat/2,single=single,split=half)
    if parts:
        profiles['aligned'] = 1-.5*parts[0][1][:,0]
    warp(name,L,profiles,parts)


if __name__=='__main__':
    displacement()
    for name in 'AB':
        test(name)
    assert [row['minimum'] for row in tables['access']]==[4,4,2,3,3,2]
    assert all(row['nonPreservingProbes']==12 for row in tables['blocks'])
    assert [sum(row['closed'] for row in tables['blocks'] if row['profile']==key)
            for key in ('flat','common','single','split','aligned')]==[4,4,0,0,1]
    for key,rows in tables.items():
        with (out/(key+'.csv')).open('w',newline='') as f:
            writer = csv.DictWriter(f, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
    print('Phase 313 passed')
