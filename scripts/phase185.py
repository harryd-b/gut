"""Phase 185. Frozen-clock transfer across radial detectors."""
import sys
from pathlib import Path
from itertools import product
import numpy as np
import pandas as pd
from scipy.linalg import block_diag, expm
from phase185_controls import lattice, gaussian, profile

pairs = [(i, j) for i in range(8) for j in range(i, 8) if i == j or i%4 != j%4]
I, J = np.array(pairs).T
t = np.linspace(0, 3, 2401)
times = (.4, 1., 2.)
nodes, weights = np.polynomial.legendre.leggauss(64)
norm = np.linalg.norm


def build(x, w, U, P, R, kind, k):
    u = np.round(x[:, None]/R, 13)
    if kind == 'sine':
        extra = np.sin(np.pi*u*np.arange(1, k+1))*(u < 1)
    else:
        extra = (np.ceil(u*k-1e-11) == np.arange(1, k+1)).astype(float)
    Q, L = np.linalg.qr(np.column_stack((P, extra/norm(extra, axis=0))))
    F = U.T@Q
    G, S, e, cov, sigma = gaussian(w, F)
    n = len(e)
    O = np.linalg.qr(np.random.default_rng(185).normal(size=(n, n)))[0]
    M = block_diag(O, O)
    rotated = gaussian(w, F@O)[0]
    err = norm(rotated-M.T@G@M)/norm(G)
    sym = np.eye(2*n)[np.r_[n:2*n, :n]]
    sym[n:] *= -1
    for s in times:
        E = expm(G*s)
        for C in (sym, cov):
            err = max(err, norm(E@C@E.T-C)/max(1, norm(C)))
        err = max(err, norm(E[:n, n:]-(S*np.sin(e*s))@S.T))
    if err > 1e-8:
        raise ArithmeticError(float(sigma), float(err))
    V = Q.T@P
    return V, G, S, e, sigma, err, np.linalg.cond(L)


def hidden(V, G, S, e, rebuilt, i, j):
    n = len(e)
    v = V[:, [i, j]]
    # Complete the two visible directions to an orthogonal frame.
    W = np.linalg.qr(v, mode='complete')[0][:, 2:]
    X, Y = block_diag(v, v), block_diag(W, W)
    A, B, C, D = X.T@G@X, X.T@G@Y, Y.T@G@X, Y.T@G@Y
    d, Z = np.linalg.eig(D)
    left, right = B@Z, np.linalg.solve(Z, C)
    T = np.linalg.inv(S)
    q, p = (v.T@S)* (v.T@S)[0], (v.T@T.T)*(v.T@S)[0]
    for s in times:
        u = np.r_[s, (nodes+1)*s/2]
        hist = np.column_stack((np.sin(np.outer(u, e))@q.T, np.cos(np.outer(u, e))@p.T))
        feedback = left@np.sum((hist[1:]@right.T)*np.exp(np.outer(s-u[1:], d))
                               *weights[:, None]*s/2, axis=0)
        exact = X.T@G@expm(G*s)@X[:, 2]
        err = norm(exact-A@hist[0]-feedback)/max(1, norm(exact))
        assert err < 1e-8, err
        yield [i, j, s, hist[0, 1], expm(A*s)[1, 2], expm(rebuilt*s)[1, 2],
               feedback[1].real, err]


def measure(y, ref, slope, i, j):
    gap = round(abs(i%4-j%4)*.6-.4+.05*(i//4+j//4), 2) if i != j else 0
    window = slice(round(800*gap), round(800*(gap+.8 if gap else 2))+1)
    peak = max(abs(ref[window]))
    assert peak > 1e-6
    def scores(a, stride):
        b = abs(a[::stride])/peak
        early = np.max(b[:int(np.ceil(round(.9*gap*800/stride, 8)))], initial=0)
        def arrival(level):
            idx = np.argmax(b >= level)
            return idx*stride/800 if idx else np.nan
        return [early, *(arrival(z) for z in (.01, .05, .10))]
    obs, target = scores(y, 1), scores(ref, 1)
    coarse = scores(y, 2)
    a, b = y[window], ref[window]
    error = norm(a-b)/norm(b)
    passed = error < .1 and (not gap or (obs[0] < .01 and abs(obs[2]-target[2]) < .05))
    return [i, j, gap, slope, *obs, *target, error, int(passed),
            abs(coarse[0]-obs[0]), abs(coarse[2]-obs[2]), abs(error-norm((a-b)[::2])/norm(b[::2]))]


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    sol = profile()
    rows, checks, memory, curves, returns, changes, bounds = [], [], [], [], [], [], []
    cache = {}
    frozen = None
    for h, wall, free in product((.005, .01, .02), (18, 12), (1, 0)):
        print(h, wall, free, flush=True)
        x, w, U, P = lattice(sol, h, wall, free)
        F = U.T@P
        # Bound the contribution of undersampled physical frequencies.
        tail = w > .5/(t[1]-t[0])
        weight = abs(F[tail][:, I]*F[tail][:, J])
        bounds.append([h, wall, free, w.max(), np.max(weight.sum(axis=0)),
                       np.max((weight/w[tail,None]).sum(axis=0))])
        ref = np.sin(np.outer(t, w))@((F[:, I]*F[:, J])/w[:, None])
        rebuilt = {(i,j): gaussian(w, F[:, [i,j]])[0] for i,j in pairs if i != j}
        for R, kind, k in product((2.6, 3.8, 5.), ('sine','cell'), (32,16,8,4)):
            key = (h, wall, free, R, kind, k)
            try:
                V, G, S, e, sigma, err, cond = build(x, w, U, P, R, kind, k)
            except ArithmeticError as exc:
                checks.append([*key, *exc.args])
                continue
            H = V.T@S
            coeff = (H[I]*H[J]).T
            rate = e@coeff
            if frozen is None:
                assert key[:5] == (.005,18,1,2.6,'sine')
                frozen = rate[0]
                print('frozen', key, frozen, flush=True)
            assert min(rate[0], frozen) > 0
            assert e.max()/min(rate[0], frozen)*(t[1]-t[0]) < .5
            checks.append([*key, sigma, err, cond, len(e), e.max(), rate[0], frozen])
            for mode, a in [('fixed', frozen), ('local', rate[0])]:
                y = np.sin(np.outer(t/a, e))@coeff
                for m, (i,j) in enumerate(pairs):
                    rows.append([*key, mode, *measure(y[:, m], ref[:, m], rate[m]/a, i, j)])
                if mode == 'fixed':
                    for axis, index, other in [('span',5,k*2), ('h',0,h/2), ('wall',1,18)]:
                        prev = key[:index]+(other,)+key[index+1:]
                        if prev in cache and key != prev:
                            delta = norm(y-cache[prev], axis=0)/norm(cache[prev], axis=0)
                            changes.append([*key, axis, delta.max(), np.median(delta)])
                    cache[key] = y
                    if h == .005 and wall == 18 and R == 2.6:
                        for m in (1,2,3):
                            curves.extend([*key, m, u, b, c] for u,b,c in zip(t[::8],ref[::8,m],y[::8,m]))
            # Normalized return of the initial momentum in normal coordinates.
            s = np.arange(0, 40.001, .01)
            z = np.abs(np.exp(1j*np.outer(s, e))@(H[0]**2))/sum(H[0]**2)
            cycles = np.dot(H[0]**2,e)/sum(H[0]**2)/(2*np.pi)
            for end in (10, 20, 40):
                segment = z[end*50:end*100+1]
                below = np.flatnonzero(z[:end*100+1] <= np.exp(-1))
                first = s[below[0]] if len(below) else np.nan
                returns.append([*key, end, segment.max(), np.sqrt(np.mean(segment**2)),
                                cycles, first, cycles*first, cycles*end,
                                max(z[below[0]:end*100+1]) if len(below) else np.nan])
            for i,j in rebuilt:
                memory.extend([*key,*r] for r in hidden(V,G,S,e,rebuilt[i,j],i,j))
    def save(name, columns, data):
        frame = pd.DataFrame(data, columns=('h wall free radius basis k '+columns).split())
        frame.to_csv(out/(name+'.csv'), index=False, float_format='%.10g', lineterminator='\n')
    save('checks','sigma residual condition rank maxfreq rate frozen',checks)
    save('response','mode i j gap slope early t1 t5 t10 baseline b1 b5 b10 error passed gridEarly gridTime gridError',rows)
    save('memory','i j s full truncated rebuilt feedback residual',memory)
    save('returns','end peak rms cycles_per_s first_cross cycles_to_cross window_cycles rebound',returns)
    pd.DataFrame(bounds, columns='h wall free maxfreq slope_bound amplitude_bound'.split()).to_csv(
        out/'bounds.csv', index=False, float_format='%.10g', lineterminator='\n')
    save('changes','axis worst median',changes)
    save('curves','j t physical predicted',curves)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
