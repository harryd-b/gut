"""Phase 152. Sample exact profiles and differentiate without analytic derivatives."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal


def measure(field, t, h, mass, momentum):
    x = np.arange(-round(48/h), round(48/h)+1)*h
    a, b, c = (field(x, t+dt) for dt in (-h, 0, h))
    dt = (c-a)[1:-1]/(2*h)
    dx = (b[2:]-b[:-2])/(2*h)
    residual = ((a+c)[1:-1]-b[2:]-b[:-2])/h**2 + np.sin(b[1:-1])
    energy = h*np.sum((dt**2+dx**2)/2 + 2*np.sin(b[1:-1]/2)**2)
    p = -h*np.dot(dt, dx)
    invariant = np.sqrt(energy**2-p**2)
    return [(b[-1]-b[0])/(2*np.pi), energy, p, invariant,
            abs(energy/np.hypot(mass, momentum)-1), abs(p-momentum),
            abs(invariant/mass-1), np.max(abs(residual))]


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    rows, modes = [], []
    for h in (.04, .02, .01):
        for v in (0, -.4, .4, -.8, .8):
            gamma = 1/np.sqrt(1-v*v)
            def kink(x, t):
                return 4*np.arctan(np.exp(gamma*(x-v*t)))
            rows.append(['kink', v, 0, h, *measure(kink, 0, h, 8, 8*gamma*v)])
        for w in (.25, .5, .75, .95):
            eta = np.sqrt(1-w*w)
            def breather(x, t):
                return 4*np.arctan(eta*np.sin(w*t)/(w*np.cosh(eta*x)))
            for j in range(8):
                rows.append(['breather', w, j, h,
                             *measure(breather, j*np.pi/(4*w), h, 16*eta, 0)])
        for L in (12, 24, 48):
            x = np.arange(1-round(L/h), round(L/h))*h
            diag = 2/h**2 + np.cos(4*np.arctan(np.exp(x)))
            vals = eigh_tridiagonal(diag, np.full(len(x)-1, -1/h**2),
                                    select='i', select_range=(0, 3), eigvals_only=True)
            modes.append([L, h, *vals])
    for name, header, data in [
        ('waves', 'family v_or_w eighth h Q E P M rel_E abs_P rel_M max_residual', rows),
        ('modes', 'half_width h eig0 eig1 eig2 eig3', modes)]:
        with (out/(name+'.csv')).open('w', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(header.split())
            writer.writerows(data)
    for h in (.04, .02, .01):
        errors = np.max([r[-4:] for r in rows if r[3] == h], axis=0)
        print(h, errors)
        if h == .01 and not np.all(errors < [.001, .001, .001, .005]):
            raise ValueError('Registered numerical tolerance failed')
    print(modes[-3:])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
