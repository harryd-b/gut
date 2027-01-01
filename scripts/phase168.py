"""Phase 168. Open radial scattering and compact pulses on the 161 profile."""
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp
from scipy.signal import find_peaks
import phase161 as base


def profile():
    z = np.linspace(-14, 11, 1201)
    sol = solve_bvp(base.rhs, base.boundary, z, base.trial(np.exp(z)/.45),
                    tol=1e-9, max_nodes=50000)
    if not sol.success or not np.all(sol.y[1] < 0):
        raise RuntimeError(sol.message)
    return sol


def potential(sol, x, free):
    if free:
        return 2/x**2
    f = sol.sol(np.log(x))[0]
    return (2*np.cos(2*f)+(base.qp(f)**2-2*base.charge(f)*np.sin(2*f)/np.pi)/x**2)/x**2


def match(k, radius, samples, h, integral):
    z = k*radius
    j = np.sin(z)/z-np.cos(z)
    n = -np.cos(z)/z-np.sin(z)
    dj = np.sin(z)-j/z
    dn = -np.cos(z)-n/z
    a, b, u, d, e = samples
    du = (a-8*b+8*d-e)/(12*h*k)
    cosine, sine = u*dn-du*n, u*dj-du*j
    return np.unwrap(np.arctan2(sine, cosine)), integral/(cosine**2+sine**2)


def scatter(sol, h, k, free):
    x = h*np.arange(1, round(24/h)+3)
    v = potential(sol, x, free)
    b = h*h/12
    factor = 1+b*k*k
    c = (v[0]-2/h**2-k*k)/10
    u1, u2 = 1+c*h*h, 4*(1+4*c*h*h)
    prev, curr = (factor-b*v[0])*u1, (factor-b*v[1])*u2
    integral = h*(u1*u1+u2*u2)
    results = {}
    samples = []
    for i in range(2, len(x)+1):
        u = curr/(factor-b*v[i-1])
        prev, curr = curr, 12*u-10*curr-prev
        if i > 2 and i <= round(2/h):
            integral += (.5 if i == round(2/h) else 1.)*h*u*u
        for radius in (12, 24):
            offset = i-round(radius/h)
            if abs(offset) <= 2:
                samples.append(u)
            if offset == 2:
                results[radius] = match(k, radius, samples, h, integral)
                samples = []
    return results


def spectrum(out, sol, h):
    k = np.linspace(.02, 30, round(29.98/(2*h))+1)
    raw = scatter(sol, h, k, False)
    baseline = scatter(sol, h, k, True)
    rows, peaks = [], []
    for r in raw:
        phase, core = raw[r]
        free, ref = baseline[r]
        shift = phase-free
        delay = 2*np.gradient(shift, k, edge_order=2)
        zeros = 2*np.gradient(free, k, edge_order=2)
        rows.extend(zip(np.full_like(k, r), k, shift, delay, core, ref, free, zeros))
        idx, props = find_peaks(delay, height=0, prominence=.05)
        for i, prominence in zip(idx, props['prominences']):
            peaks.append([r, k[i], delay[i], prominence, shift[i], core[i], ref[i]])
        print('scan', h, r, 'peaks', k[idx], delay[idx], 'max free',
              max(abs(free)), max(abs(zeros)), flush=True)
    tag = str(round(1/h))
    base.save(out, 'scan_'+tag, 'radius omega phase delay core free_core free_phase free_delay', rows)
    base.save(out, 'peaks_'+tag, 'radius omega delay prominence phase core free_core', peaks)


def pulse(sol, h, a, free):
    dt = .4*h
    wall = 34 if h > .003 else 40
    x = h*np.arange(1, round(wall/h))
    v = potential(sol, x, free)
    coef = 2-2*(dt/h)**2-dt*dt*v
    speed = x*x*np.maximum(1-(x/a)**2, 0)**5
    speed /= np.sqrt(h*(speed@speed))
    prev = np.zeros(len(x)+2)
    u = prev.copy()
    u[1:-1] = dt*speed
    m = round(2/h)
    d = round(.4/h)
    flux = 0.
    rows, signal = [], []

    def energy(old, new, count):
        w = (new[1:count+1]-old[1:count+1])/dt
        return h*(w@w+(v[:count]*new[1:count+1])@old[1:count+1]
                  +np.diff(old)@np.diff(new)/h**2)

    for step in range(1, round(24/dt)+1):
        t = step*dt
        signal.append(u[d])
        if step % round(.01/dt) == 0 or step == 1:
            core = energy(prev[:m+1], u[:m+1], m)
            total = energy(prev, u, len(x))
            rows.append([h, wall, a, int(free), t, u[d], t-dt/2, core, flux, total])
        nxt = np.zeros_like(u)
        nxt[1:-1] = coef*u[1:-1]+(dt/h)**2*(u[2:]+u[:-2])-prev[1:-1]
        flux -= (nxt[m]-prev[m])*(u[m+1]-u[m])/h
        prev, u = u, nxt
    values = np.array(rows)
    err = max(abs(values[:, -1]-1))
    balance = max(abs(values[:, -2]+values[:, -3]-1))
    assert max(err, balance) < 1e-7
    signal = np.array(signal)
    maxima = find_peaks(signal, height=1e-8*max(abs(signal)))[0]
    fits = []
    for lo, hi in ((3, 12), (6, 18)):
        times = (maxima+1)*dt
        idx = maxima[(times >= lo) & (times <= hi)]
        omega = rate = ''
        if len(idx) >= 4:
            times = (idx+1)*dt
            omega = 2*np.pi/np.polyfit(np.arange(len(idx)), times, 1)[0]
            rate = -np.polyfit(times, np.log(signal[idx]), 1)[0]
        fits.append([h, a, int(free), lo, hi, len(idx), omega, rate, err, balance])
    print('pulse', h, a, free, [i[5:8] for i in fits], 'core',
          values[[300, 600, 1200, 2400], -3], flush=True)
    return rows, fits


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    sol = profile()
    rows, fits = [], []
    for h in (.005, .0025):
        spectrum(out, sol, h)
        for a in (.8, 1.2):
            for free in (False, True):
                data, fit = pulse(sol, h, a, free)
                rows.extend(data)
                fits.extend(fit)
    base.save(out, 'pulses', 'step wall width free time signal half_time core flux total', rows)
    base.save(out, 'fits', 'step width free start end positive_peaks omega amplitude_rate total_error balance_error', fits)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
