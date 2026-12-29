"""Two-defect observables and independent channel-count tests for Phase 312."""
import csv
from itertools import product, permutations
from pathlib import Path
import numpy as np
from sympy import Matrix, isprime
from phase310 import enumerate_group
from phase311 import canon

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase312'
out.mkdir(parents=True,exist_ok=True)


def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def near(x,y):
    assert np.max(abs(np.asarray(x)-y)) < 1e-8, (x,y)


def defects(n):
    # One common angular chart. Spectral integration of neutral ramp pairs.
    u = np.arange(n)/n
    step = 2*np.pi/n
    k = np.arange(n//2+1)
    s = np.zeros(n)
    s[1:] = -1/np.tan(np.pi*u[1:])
    jac_inv = 2*np.sin(np.pi*u)**2
    ramp = np.zeros(n)
    mask = u<1/64
    ramp[mask] = np.exp(-1/(1-(64*u[mask])**2))
    ramp += np.roll(ramp[::-1],1)
    ramp[0] /= 2
    ramp /= step*ramp.sum()

    def plateau(left,right):
        j = np.roll(ramp,left*n//32)-np.roll(ramp,right*n//32)
        spec = np.fft.rfft(j)
        spec[0] = 0
        spec[1:] /= 1j*k[1:]
        h = np.fft.irfft(spec,n)
        return h-h[0],j

    def integrate(j):
        return step*j.sum()

    def occupation(h):
        coeff = np.fft.rfft(h)/n
        weights = 2*np.pi*k*abs(coeff)**2
        return weights.sum(),k@weights

    h,j = plateau(4,14)
    rows,raw = [],[]
    cases = [('cross1',6,16,1),('cross2',10,20,1),('nested',7,11,0),
             ('separate',17,27,0),('sharedRamp',14,24,None)]
    for label,l,r,expected in cases:
        f,d = plateau(l,r)
        cross = integrate(h*d)
        near(cross,-integrate(f*j))
        if expected is not None:
            near(cross,expected)
        pj,pd = occupation(h),occupation(f)
        for t in (-1.,0.,1.):
            left = np.pi*np.maximum(t-s,0)*jac_inv
            right = np.pi*np.maximum(s-t,0)*jac_inv
            measurements = []
            for a,b in product((1,-1),repeat=2):
                profile = a*h+b*f
                current = a*j+b*d
                M,H = occupation(profile)
                near(H,integrate(current**2)/2)
                values = np.array([integrate(left*current**2),integrate(right*current**2),
                                   integrate(jac_inv*current**2)/2,M,H])
                measurements.append(a*b*values)
                if n==16384:
                    raw.append(dict(case=label,cut=t,a=a,b=b,Sminus=values[0],
                                    Splus=values[1],translation=values[2],vacuumCost=M,rotation=H))
            mixed = sum(measurements)/4
            near(mixed[:3],[2*integrate(left*j*d),2*integrate(right*j*d),integrate(jac_inv*j*d)])
            near(mixed[4],integrate(j*d))
            if expected is not None:
                near(mixed[[0,1,2,4]],0)
            rows.append(dict(n=n,case=label,cut=t,crossing=cross,left=mixed[0],right=mixed[1],
                             translation=mixed[2],vacuumMix=mixed[3],rotation=mixed[4],
                             vacuum1=pj[0],vacuum2=pd[0],rotation2=pd[1]))
    return rows,raw


def perm_test(name,actions,adjacency,quotients):
    n = len(adjacency)
    # Every block system has exactly one block containing vertex zero.
    blocks = []
    for bits in range(1,2**(n-1)-1):
        block = {0}|{i+1 for i in range(n-1) if bits>>i & 1}
        if n%len(block):
            continue
        if all(not (image & block) or image==block
               for g in actions for image in [{g[i] for i in block}]):
            blocks.append(sorted(block))
    assert len({g[0] for g in actions})==n
    # Orbits on unordered pairs determine symmetric invariant matrices.
    pairs = {min(tuple(sorted((g[i],g[j]))) for g in actions)
             for i in range(n) for j in range(i+1,n)}
    L = np.diag(adjacency.sum(axis=1))-adjacency
    zero = n-Matrix(L).rank()
    assert zero==1
    for block in blocks:
        parts = sorted({tuple(sorted(g[i] for i in block)) for g in actions})
        m = len(parts)
        B = np.array([[int(i in part) for part in parts] for i in range(n)])
        k = len(block)
        assert np.array_equal(B.T@B,k*np.eye(m,dtype=int))
        acts = {tuple(parts.index(tuple(sorted(g[i] for i in part))) for part in parts)
                for g in actions}
        pairs_q = {min(tuple(sorted((g[i],g[j]))) for g in acts)
                   for i in range(m) for j in range(i+1,m)}
        compressed = B.T@L@B
        leakage = k*L@B-B@compressed
        if not leakage.any():
            assert Matrix(compressed).rank()==m-1
            near(B.T@np.ones(n),np.full(m,k))
            near(np.ones(m)@(B.T@B)@np.ones(m),n)
            for z in (.1,1.):
                projected = np.linalg.solve(z*B.T@B+compressed,B[0])
                near((z*np.eye(n)+L)@B@projected,B@B[0]/k)
                near(z*projected.mean(),1/n)
            assert np.linalg.norm(B@B[0]/k-np.eye(n)[0])>0
        spectrum = (Matrix(compressed)/k).eigenvals()
        quotients.append(dict(model=name,block=str(block),size=k,channels=m,groupOrder=len(acts),
                              pairOrbits=len(pairs_q),closed=not leakage.any(),
                              maxLeak=np.max(abs(leakage))/k,kineticFactor=k,
                              frequencySquared=str(sorted(spectrum.items())),uniformResidue=1/(k*m)))
    return dict(model=name,N=n,prime=bool(isprime(n)),permutations=len(actions),
                primitive=not blocks,blocksAtZero=str(blocks),contrastIrreducible=len(pairs)==1,
                pairOrbits=len(pairs),uniformModes=zero,siteAlgebraDimension=n*n)


def channels():
    rows,exchange,quotients = [],[],[]
    for name in 'AB':
        with np.load(root/f'data/phase125/{name}max.npz') as data:
            r = data['readings'][data['blocks']==0].astype(int)
            O = data['omega'].astype(int)
        group = enumerate_group(r,O)
        idx = {canon(x):i for i,x in enumerate(r)}
        actions = {tuple(idx[canon(g@x)] for x in r) for g in group}
        adjacency = abs(r@O@r.T)
        rows.append(perm_test(name,actions,adjacency,quotients))
        n = len(r)
        L = np.diag(adjacency.sum(axis=1))-adjacency
        P = np.ones((n,n))/n
        near(L@P,np.zeros_like(L))
        for scale in (.5,1.,2.):
            K = scale*np.eye(n)
            V = scale*L
            near(np.linalg.solve(K,V),L)
            z = .125
            G = np.linalg.inv(z*K+V)
            near(z*P@G,P/scale)
            near(K[0,1],0)
            near(np.linalg.inv(K)[0,1],0)
            exchange.append(dict(surface=name,N=n,scale=scale,residue=1/(n*scale),
                                 inverseMixed=0,totalStrength=1/scale))
    rows.append(perm_test('S4',list(permutations(range(4))),np.ones((4,4),int)-np.eye(4,dtype=int),quotients))
    save('quotients',quotients)
    save('channels',rows)
    save('exchange',exchange)
    print(rows)
    assert isprime(137)
    save('cyclic',[dict(N=n,prime=bool(isprime(n)),properDivisors=str([d for d in range(2,n) if n%d==0]),
                        divides48=48%n==0,divides10=10%n==0) for n in (4,5,12,137)])


if __name__=='__main__':
    lo,_ = defects(8192)
    hi,raw = defects(16384)
    print('Maximum grid discrepancy',max(abs(a[key]-b[key]) for a,b in zip(lo,hi)
                                        for key in a.keys()-{'case','n'}))
    for a,b in zip(lo,hi):
        for key in a.keys()-{'case','n'}:
            near(a[key],b[key])
    near(hi[0]['vacuum2'],hi[3]['vacuum2'])
    assert abs(hi[0]['vacuumMix']-hi[3]['vacuumMix'])>1e-3
    assert abs(hi[-1]['translation'])>1e-3
    save('defects',lo+hi)
    save('signed',raw)
    channels()
    print('Checks passed')
