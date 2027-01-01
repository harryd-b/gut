"""Marked interval return, coherent trains, transverse and warp controls."""
from pathlib import Path
import csv
from itertools import product
import numpy as np
from scipy.integrate import quad, solve_ivp
from phase125_generate import polygon, elements

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase367'
out.mkdir(exist_ok=True)


def save(name, header, rows):
    with (out/(name+'.csv')).open('w', newline='', encoding='utf8') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def apply(m, x):
    return (m[0, 0]*x+m[0, 1])/(m[1, 0]*x+m[1, 1])


c, _, w, _ = polygon(8)
L = 2*np.arccosh(c)
a, b, _ = elements(8, 3.06, 1)
archive = root/'data'/'phase366'
anchors = np.loadtxt(archive/'anchors.csv', delimiter=',', skiprows=1)
angles = anchors[:, 3:]
z = (1j*a.imag[:, None]+np.sqrt(a.real**2-1)[:, None]*np.array([-1, 1]))/b.conj()[:, None]
assert len(z) == 72 and max(abs(2*np.arccosh(a.real)-L)) < 1e-10
for pair in np.exp(1j*angles):
    for order in (pair, pair[::-1]):
        assert np.sum(np.max(abs(z-order), axis=1) < 1e-9) == 1
# Native log cross ratio increases by L on each repeller-to-attractor arc.
native = []
for i, (r, t) in enumerate(z):
    x = r*np.exp(0.5j*(np.angle(t/r) % (2*np.pi)))
    image = (a[i]*x+b[i])/(b[i].conjugate()*x+a[i].conjugate())
    shift = np.log(abs((image-r)*(x-t)/((image-t)*(x-r))))
    native.append([i, shift, abs(shift-L)])
assert max(row[-1] for row in native) < 1e-9
save('native', 'axis shift abs_error', native)

# The inverse conjugate acts forward on the long complementary interval.
G = np.array([[[c, u], [u.conjugate(), c]] for u in w])
H = G[0]@G[1]
D = H@G[6]@G[5]@G[4]
r, t = apply(H, np.array([1j, -1j]))
lo, hi = np.angle(t), np.angle(r)
assert 0 < lo < hi < np.sort(angles.ravel())[1]
assert np.max(abs(apply(D, np.array([r, t]))-[r, t])) < 1e-9


def coord(x):
    return np.log(abs((x-r)/(x-t)))


x = np.exp(1j*angles)
y = coord(x)
error = abs(coord(apply(D, x))-y-L).max()
assert error < 1e-8
eps = min(np.diff(np.sort(y.ravel())))/10
q = y[anchors[:, 1] == 0].ravel()
span = np.ptp(q)+2*eps
assert span < L/2
W = np.kron(np.eye(12), [[1, -1]])
C = 0.5*W@np.sign(q[None, :]-q[:, None])@W.T
assert np.array_equal(C, np.loadtxt(archive/'crossing_near.csv', delimiter=',', skiprows=1))
assert C[0, 1] == 1
save('observer', 'L lo hi error eps span', [[L, lo, hi, error, eps, span]])
print('observer', L, lo, hi, error, eps, span, max(row[-1] for row in native))
# Disjoint cells imply exact pair response C01 times discrete autocorrelation.
trains = []
for N in (1, 3, 5, 11, 31, 101, 501):
    j = np.arange(N)
    for name, vec in [('flat', np.ones(N)), ('alternate', (-1.)**j),
                      ('sine', np.sin(np.pi*(j+1)/(N+1))),
                      ('decay', 0.7**abs(j-N//2))]:
        vec = vec/np.linalg.norm(vec)
        auto = np.correlate(vec, vec, 'full')[N-1:]
        val = lambda k: auto[k] if k < N else 0.
        peak = np.max(abs(vec))
        R = val(1)
        assert peak**4+R**2 <= 1+1e-12
        if name == 'sine':
            assert abs(R-np.cos(np.pi/(N+1))) < 1e-12
        if name in ('flat', 'alternate'):
            sign = 1 if name == 'flat' else -1
            assert np.allclose(auto, sign**j*(1-j/N))
        trains.append([N, name, peak, R, val(2), val(5), 1-peak**4-R**2])
save('trains', 'N rule peak lag1 lag2 lag5 slack', trains)
# Independent shape control. A compact smooth bump and minus its derivative
# give unit pairing after normalization. Integrate actual overlaps at shifts.
def slope(x):
    u = 10*x/L
    if abs(u) >= 1:
        return 0.
    return -20*u/L*np.exp(-1/(1-u*u))/(1-u*u)**2


def inner(m):
    return quad(lambda x: slope(x-m*L)*slope(x), -L/10, L/10, epsabs=1e-12)[0]


test = []
for k in range(7):
    obs = sum(inner(i+k-j) for i in range(5) for j in range(5))/(5*inner(0))
    assert abs(obs-max(0, 1-k/5)) < 1e-12
    test.append([k, obs])
save('pulse', 'step lag_response', test)
# Fourier integral of the smoothed first-lift profiles in one period.
def bump(x):
    return np.exp(-1/(1-x*x)) if abs(x) < 1 else 0.


def shape(k):
    return quad(lambda x: bump(x)*np.cos(k*eps*x), -1, 1, epsabs=1e-13)[0]


lines = []
for twist in (0, 0.5):
    for n in range(7):
        k = 2*np.pi*(n+twist)/L
        f = -W@q if k == 0 else (W@np.expm1(-1j*k*q))*shape(k)/(1j*k*shape(0))
        lines.append([twist, n, k, np.vdot(f, f).real/L**2, k*np.vdot(f, f).real/L])
save('lines', 'twist n frequency profile_power absolute_trace_commutator_coefficient', lines)
# A single scalar character on the native classes constrains their twists.
with np.load(root/'data/phase125/Amax.npz') as data:
    X = data['readings'][data['blocks'] == 0].astype(int)
    X = X[np.argsort(X % 2 @ [8, 4, 2, 1])]
assert np.array_equal(X[0], X[1]+X[2])
assert abs(round(np.linalg.det(X[[0, 1, 3, 6]]))) == 1
chars = []
for bits in product((0, 1), repeat=4):
    twists = X@bits % 2
    chars.append([''.join(map(str, bits)), sum(twists), ''.join(map(str, twists))])
assert np.array_equal(np.bincount([r[1] for r in chars]), [1,0,0,0,0,0,12,0,3])
save('characters', 'bits flipped mask', chars)
# Curvature -1 transverse Jacobi data and time changes on the same orbit.
M = np.array([[np.cosh(L), np.sinh(L)], [np.sinh(L), np.cosh(L)]])
assert np.allclose(np.linalg.eigvalsh(M), np.exp([-L, L]))
warps = []
for mode in ('flat', 'periodic', 'tanh'):
    def speed(u):
        if mode == 'flat':
            return 1.
        return 1+0.6*(np.cos(2*np.pi*u/L) if mode == 'periodic' else np.tanh(u))

    def rhs(s, state):
        u, A, B, E, F = state
        return speed(u)*np.array([1., E, F, A, B])

    times = [quad(lambda x: 1/speed(x), i*L, (i+1)*L, epsabs=1e-12, epsrel=1e-12)[0]
             for i in range(2)]
    if mode == 'periodic':
        assert max(abs(np.array(times)-L/0.8)) < 1e-11
    sol = solve_ivp(rhs, (0., times[0]), [0., 1., 0., 0., 1.], method='DOP853',
                    atol=1e-13, rtol=1e-13)
    assert sol.success
    end = sol.y[:, -1]
    err = max(abs(end[0]-L), abs(end[1:].reshape(2, 2)-M).max())
    assert err < 1e-9
    warps.append([mode, *times, speed(L)-speed(0), np.exp(L), L/times[0], err])
save('warp', 'rule first_time second_time speed_jump multiplier rate error', warps)
print(warps, lines[:2])
