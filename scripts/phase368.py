"""Interval vacuum on the marked deck translates of Phase 367."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from scipy.interpolate import CubicSpline

root = Path(__file__).resolve().parents[1]/'data'
out = root/'phase368'
out.mkdir(exist_ok=True)
pi = np.pi


def save(name, header, rows):
    with (out/(name+'.csv')).open('w', newline='', encoding='utf8') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def read(name):
    return np.loadtxt(root/name, delimiter=',', skiprows=1)


L, lo, hi, _, eps, span = read('phase367/observer.csv')
anchors = read('phase366/anchors.csv')
x = np.exp(1j*anchors[anchors[:, 1] == 0, 3:].ravel())
y = np.log(abs((x-np.exp(1j*hi))/(x-np.exp(1j*lo))))
W = np.kron(np.eye(12), [[1., -1.]])
d = y[:, None]-y[None, :]
C = -W@np.sign(d)@W.T/2
area = -W@y
assert np.array_equal(C, read('phase366/crossing_near.csv'))
assert abs(np.ptp(y)+2*eps-span) < 1e-12 and span < L/2
assert min(np.diff(np.sort(y))) > 4*eps


def bump(t):
    return np.exp(-1/(1-t*t)) if abs(t) < 1 else 0.


def integrate(f, a, b):
    return quad(f, a, b, epsabs=2e-13, epsrel=2e-13, limit=200)[0]


norm = integrate(bump, -1, 1)


def density(t):
    return 2*integrate(lambda u: bump(u)*bump(u+t), -1, 1-t)/norm**2


# Distribution of the absolute difference of two independent bump draws.
assert abs(integrate(density, 0, 2)-1) < 1e-11
logmean = integrate(lambda t: density(t)*np.log(t), 0, 2)


def blocks(width, order, count=16):
    t, weights = roots_legendre(order)
    t = t+1
    weights *= np.array([density(u) for u in t])
    assert abs(sum(weights)-1) < 1e-10
    delta = width*np.r_[t, -t]
    prob = np.tile(weights/2, 2)
    result = []
    for m in range(count+1):
        dist = np.abs(d[:, :, None]+m*L+delta)
        if m:
            # Linear part of log(2 sinh) cancels for separated neutral pairs.
            kernel = np.log1p(-np.exp(-dist))@prob
        else:
            kernel = np.log(2*np.sinh(dist/2))@prob
            z = width*t/2
            diag = np.log(width)+logmean+weights@np.log(np.sinh(z)/z)
            np.fill_diagonal(kernel, diag)
        result.append(-W@kernel@W.T/(2*pi))
    return np.array(result)


B = blocks(eps, 96)
err = np.max(abs(B-blocks(eps, 48)))
assert err < 1e-10
tail = 4*np.exp(span-17*L)/(pi*(1-np.exp(-L))*(1-np.exp(span-17*L)))
assert tail < 1e-19
save('blocks', 'lag i j covariance', ([m, i, j, b[i,j]] for m, b in enumerate(B)
                                      for i in range(12) for j in range(12)))


def block(m):
    if abs(m) >= len(B):
        return np.zeros_like(B[0])
    return B[m] if m >= 0 else B[-m].T


def summed(arr, sign):
    return arr[0]+sum(sign**m*(v+v.T) for m, v in enumerate(arr[1:], 1))


V = summed(B, 1)
U = summed(B, -1)
Z = np.outer(area, area)/(2*pi*L)
assert np.linalg.matrix_rank(Z) == 1
assert abs(np.trace(Z)-read('phase367/lines.csv')[0,3]*L/(2*pi)) < 1e-13
print('max block error, tail, V0, B1, V, U, Z00, trZ', err, tail, B[0,0,0],
      B[1,0,0], V[0,0], U[0,0], Z[0,0], np.trace(Z))
limits = []
for name, A in [('cell', B[0]), ('periodic', V), ('alternating', U), ('periodic_ac', V-Z)]:
    eig = np.linalg.eigvalsh(A+0.5j*C)
    assert eig.min() > 0
    limits.append([name, A[0,0], np.trace(A), eig.min(), eig.max()])
save('limits', 'case variance0 trace minimum_quantum maximum_quantum', limits)
print(limits)
# Matrix-valued finite envelopes and fixed receiver. Cross overlaps use
# B_m = V(S_m f_i,f_j), retaining both signs of separation.
rows = []
for N in (1, 3, 11, 31, 101, 501, 2001):
    j = np.arange(N)-N//2
    for name, vec in [('flat', np.ones(N)), ('alternate', (-1.)**j),
                      ('sine', np.cos(pi*j/(N+1))), ('decay', 0.7**abs(j))]:
        a = vec/np.linalg.norm(vec)
        def ac(m):
            k = abs(m)
            return a[k:]@a[:N-k] if k < N else 0.
        var = sum(ac(m)*block(m) for m in range(-16,17))
        shifted = sum(ac(m-1)*block(m) for m in range(-16,17))
        mid = a[N//2]
        local = sum(a[i+N//2]*block(i) for i in j if abs(i) <= 16)+0.5j*mid*C
        gram = var+0.5j*C
        v = var[0,0]
        fidelity = abs(local[0,0])**2/(v*B[0,0,0])
        best = (local[0]@np.linalg.solve(B[0]+0.5j*C,local[0].conj())).real/v
        # Coherent preparation restores the original unit commutator signal
        # when scaled by 1/mid. Mean oscillator number is squared vacuum norm.
        assert np.linalg.eigvalsh(gram).min() > 0 and fidelity <= best+1e-10 and best <= 1+1e-10
        rows.append([N, name, v, ac(1), shifted[0,0]/v, mid, fidelity, best, v/mid**2])
save('receivers', 'N rule variance R vacuum_return amplitude matched_squared span_squared unit_signal_occupation', rows)
print(rows[-4:])
resolution = []
for ratio in (2., 1., 0.5, 0.25):
    arr = blocks(ratio*eps, 64)
    resolution.append([ratio, arr[0,0,0], summed(arr,1)[0,0], arr[1,0,0], Z[0,0]])
save('resolution', 'width_ratio cell periodic neighbor zero', resolution)
# Independent positive-frequency sum for label 0. Interpolate the bump transform
# as a function of dimensionless width times frequency. Include the DC term.
def fourier_sum(end, step, twist):
    u, w = roots_legendre(240)
    w *= np.exp(-1/(1-u*u))/norm
    grid = np.linspace(0, end, round(end/step)+1)
    shape = CubicSpline(grid, np.cos(np.outer(grid, u))@w)
    value = Z[0,0] if not twist else 0.
    stop = int(end*L/(2*pi*eps)-twist)+1
    for left in range(0 if twist else 1, stop, 100000):
        k = (np.arange(left, min(left+100000, stop))+twist)*2*pi/L
        value += np.sum(4*(np.sin(k*area[0]/2)*shape(k*eps))**2/(k*np.tanh(pi*k)))/L
    return value, stop


tests = []
for twist, target in [(0., V[0,0]), (0.5, U[0,0])]:
    for end, step in [(80., 0.04), (160., 0.02)]:
        value, stop = fourier_sum(end, step, twist)
        tests.append([twist,end,step,stop,value,abs(value-target)])
        if end == 160:
            assert abs(value-target) < 1e-8
save('fourier', 'twist cutoff grid stop_exclusive value error', tests)
print(tests)
# Isolate the period average of a flat train. Endpoint derivative translates
# give its instantaneous cost. Bound its variance using the Fourier multiplier.
width = abs(area[0])+2*eps
F2 = abs(area[0])-eps*integrate(lambda t: t*density(t), 0, 2)
checks = []
for N in (1, 11, 101, 501, 2001, 1000000):
    grad = 2*F2/(N*L**2)
    lower = Z[0,0]*(1-width/(N*L))
    upper = Z[0,0]+pi*grad/6
    checks.append([N, lower, Z[0,0], upper, grad])
save('average', 'N lower limit upper derivative_norm_squared', checks)
save('checks', 'quadrature_difference tail_per_entry', [[err, tail]])
