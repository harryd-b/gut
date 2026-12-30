"""Octagon boundary observations under interval modular translation."""
from pathlib import Path
import csv
from itertools import product
import numpy as np
from scipy.integrate import quad
from phase125_generate import elements, basis

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase366'
out.mkdir(exist_ok=True)


def save(name, header, rows):
    with (out/(name+'.csv')).open('w', newline='', encoding='utf8') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


with np.load(root/'data/phase125/Amax.npz') as data:
    x = data['readings'][data['blocks'] == 0].astype(int)
    X = x[np.argsort(x % 2 @ [8, 4, 2, 1])]
    O = X @ data['omega'].astype(int) @ X.T
assert np.array_equal(O@O@O, -18*O)
a, b, v = elements(8, 3.06, 1)
p, o = basis()
rows = v @ o.T @ p
assert len(a) == 72 and np.max(abs(a.real-1-np.sqrt(2))) < 1e-10
# SU(1,1) disk map. First fixed point repels, second attracts.
z = (1j*a.imag[:, None]+np.sqrt(a.real**2-1)[:, None]*np.array([-1, 1]))/b.conj()[:, None]
error = abs((a[:, None]*z+b[:, None])/(b.conj()[:, None]*z+a.conj()[:, None])-z).max()
assert error < 1e-10 and abs(abs(z)-1).max() < 1e-10
assert np.all(abs(b.conj()*z[:, 0]+a.conj()) < 1)
groups = []
for r in X:
    ids = np.where((rows == r).all(axis=1))[0]
    inverse = np.where((rows == -r).all(axis=1))[0]
    assert len(ids) == len(inverse) > 0
    for i in ids:
        assert abs(z[inverse]-z[i, ::-1]).max(axis=1).min() < 1e-10
    groups.append(sorted(ids, key=lambda i: (round(abs(b[i]), 8), np.angle(z[i, 0]))))
ids = sum(groups, [])
assert len(set(ids)) == 36
theta = np.angle(z[ids]) % (2*np.pi)
t = np.sort(theta.ravel())
gaps = np.diff(np.r_[t, t[0]+2*np.pi])
assert min(gaps) > 1e-7
j = np.flatnonzero(gaps > max(gaps)-1e-9)[0]
cut = t[j]+gaps[j]/2
save('anchors', 'label choice abs_b repel attract',
     [[k, m, abs(b[i]), *(np.angle(z[i]) % (2*np.pi))]
      for k, g in enumerate(groups) for m, i in enumerate(g)])
print('counts, fixed error, min gap', list(map(len, groups)), error, min(gaps))


def chart(fraction):
    h = fraction*gaps[j]/2
    u = (theta-cut) % (2*np.pi)
    return np.log(np.sin((u-h)/2)/np.sin((2*np.pi-h-u)/2))


# Signed endpoint jumps, ordered in repeller/attractor pairs.
def prepare(which):
    W = np.zeros((12, 72), int)
    for k, g in enumerate(groups):
        for i in (g if which == 'sum' else [g[0 if which == 'near' else -1]]):
            l = 2*ids.index(i)
            W[k, l:l+2] = [1, -1]
    return W


def response(y, W, lag):
    d = y[None, :]-y[:, None]-lag
    return W @ (0.5*np.sign(d)) @ W.T


def bump(x):
    return np.exp(-1/(1-x*x)) if abs(x) < 1 else 0.


def integral(f):
    return quad(f, -1, 1, epsabs=1e-13, epsrel=1e-13)[0]


norm = integral(bump)
cost = integral(lambda u: bump(u)**2)/norm**2
summary, histories, spectra, warps = [], [], [], []
single = np.kron(np.eye(36, dtype=int), [[1, -1]])
links = response(chart(0.5).ravel(), single, 0)
options = np.array(list(product(*[[ids.index(i) for i in g] for g in groups])))
assert options.shape == (20736, 12)
i, j2 = np.triu_indices(12, 1)
actual = links[options[:, i], options[:, j2]]
assert np.all((actual == 0) | (actual == O[i, j2]))
miss = np.sum(actual != O[i, j2], axis=1)
save('assignments', 'misses count', zip(*np.unique(miss, return_counts=True)))
print('best', min(miss), sum(miss == min(miss)), 'unseen', sum(~actual.any(axis=0) & (O[i,j2]!=0)))
assert min(miss) > 0
best = actual[miss == min(miss)]
assert np.unique(best, axis=0).shape[0] == 24
save('coverage', 'i j target all_hits best_hits',
     zip(i, j2, O[i,j2], abs(actual).sum(axis=0).astype(int), abs(best).sum(axis=0).astype(int)))
assert np.all(response(chart(0.8).ravel(), single, 0) == links)
# L2 Gram from step integrals with exact local smoothing correction.
def smooth_gram(y, W, width):
    order = np.argsort(y)
    levels = W[:, order].cumsum(axis=1)[:, :-1]
    def loss(u):
        B = quad(bump, -1, u, epsabs=1e-13, epsrel=1e-13)[0]/norm
        return B*(1-B)
    return (levels*np.diff(y[order]))@levels.T-width*integral(loss)*(W@W.T)


gram_rows = []
extra = []
checks = []
# Independent integration in delay. Each ordered jump pair contributes
# E[max(y_b-y_a + width*(V-U),0)] for independent unit bump draws.
def temporal_gram(y, W, width):
    spread = integral(lambda v: bump(v)*quad(lambda u: (v-u)*bump(u), -1, v,
                                            epsabs=1e-13, epsrel=1e-13)[0])/norm**2
    duration = np.maximum(y[None, :]-y[:, None], 0.)+width*spread*np.eye(len(y))
    return -W@duration@W.T


for chart_id in (0.5, 0.8):
    y = chart(chart_id).ravel()
    eps = min(np.diff(np.sort(y)))/10
    for which in ('near', 'far', 'sum'):
        W = prepare(which)
        C = response(y, W, 0)
        assert np.array_equal(C, response(chart(0.5).ravel(), W, 0))
        assert np.array_equal(C, -C.T)
        G = W @ W.T
        assert np.array_equal(G, np.diag(np.diag(G))) and np.linalg.matrix_rank(G) == 12
        area = -W @ y
        for width in (eps, eps/2):
            gram = smooth_gram(y, W, width)
            residual = abs(temporal_gram(y, W, width)-gram).max()
            assert residual < 1e-11
            checks.append([chart_id, which, width, residual])
            eig = np.linalg.eigvalsh(gram)
            assert eig[0] > 0
            gram_rows.append([chart_id, which, width, eig[0], eig[-1], gram[0,0],
                              gram[0,1], G[0,0]*cost/width])
        assert np.min(abs(area)) > 1e-8
        matches = [np.count_nonzero(np.triu(C != sign*O, 1)) for sign in [1, -1]]
        summary.append([chart_id, which, eps, *matches, np.linalg.matrix_rank(C),
                        np.linalg.matrix_rank(G), area.sum()/np.sqrt(12), np.linalg.norm(area)])
        save(f'crossing_{which}', ' '.join(map(str, range(12))), C.astype(int))
        for s in (0., 3*eps, 0.25, 1., 2., 4., 8., 16.):
            # Skip unresolved samples inside a ramp overlap.
            active = y[W.any(axis=0)]
            dist = abs(active[:, None]-active[None, :]-s).min()
            if s and dist <= 2*eps:
                continue
            F = response(y, W, s)
            assert np.array_equal(F, -response(y, W, -s).T)
            histories.append([chart_id, which, s, F[0, 1], np.sum(F**2),
                              np.count_nonzero(np.triu((O == 0) & (F != 0), 1))])
        for k in (1e-6, 0.5, 1., np.sqrt(5), np.sqrt(7), 3., np.sqrt(18)):
            f = (W @ np.expm1(-1j*k*y))/(1j*k)*integral(lambda u: bump(u)*np.cos(k*eps*u))/norm
            if k < 1e-5:
                assert np.max(abs(f-area)) < 1e-4
            spectra.append([chart_id, which, k, np.vdot(f, f).real, abs(f.sum())**2/12,
                            np.linalg.norm((np.eye(12)+O@O/18)@f)**2])
    W = prepare('near')
    for name, row in [('constant', np.zeros(72)), ('common', W.sum(axis=0)/np.sqrt(12)),
                      ('other_lift', single[1])]:
        R = np.vstack([W, row])
        dimension = np.linalg.matrix_rank(smooth_gram(y, R, eps), tol=1e-10)
        assert dimension == 12+(name == 'other_lift')
        extra.append([chart_id, name, dimension, -row@y])
    # Active speed v=1+a*tanh(y). Exact travel coordinate, anchored at 0.
    for alpha in (0., 0.6, -0.6):
        def travel(x):
            return (x-alpha*np.log(np.cosh(x)+alpha*np.sinh(x)))/(1-alpha**2)
        u = travel(y)
        check = max(abs(travel(x)-quad(lambda r: 1/(1+alpha*np.tanh(r)), 0, x)[0]) for x in y)
        assert check < 1e-10 and np.array_equal(response(u, W, 0), response(y, W, 0))
        for i, g in enumerate(groups):
            pair = y[W[i] != 0]
            slope = sum(integral(lambda t: bump(t)**2*(1+alpha*np.tanh(c+eps*t)))
                        for c in pair)/(eps*norm**2)
            warps.append([chart_id, alpha, i, abs(np.diff(travel(pair))[0]), slope, check])
save('checks', 'chart choice width max_error', checks)
save('extra', 'chart preparation dimension area', extra)
save('integrals', 'chart choice width minimum maximum gram00 gram01 cost00', gram_rows)
save('tests', 'chart choice eps mismatch_plus mismatch_minus crossing_rank cost_rank common_area area_norm', summary)
save('delays', 'chart choice lag F01 norm_squared upper_zero_pairs_active', histories)
save('spectrum', 'chart choice frequency total_power common_power outside_carrier_power', spectra)
save('warps', 'chart alpha label travel_width cost error', warps)
print(summary)
print('unit ramp cost', cost)
print('warps', warps[::12])
