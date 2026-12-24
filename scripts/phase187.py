"""Continuum cone diagnostics on radial grids and a uniform string."""
import sys
from pathlib import Path
from itertools import combinations
import numpy as np
from scipy.fft import dst
from scipy.linalg import solve_banded
import pandas as pd
from phase185_controls import profile, lattice, potential

I, J = np.array(list(combinations(range(4), 2))).T


def laws(w, h):
    return {'wave': np.ones_like(w), 'squared': w, 'polynomial': 1+w*w,
            'resolvent': 1+1/(1+w*w), 'cutoff': 1+(h*w)**2}


def diagnostics(w, a, h):
    rate = w*a
    response = np.abs(np.sin(h*rate)/(h*w))
    k = np.argmax(response)
    return [a.max(), response[k], w[k], h*rate[k]]


def save(out, name, columns, rows):
    pd.DataFrame(rows, columns=columns.split()).to_csv(
        out/(name+'.csv'), index=False, float_format='%.12g', lineterminator='\n')


def homogeneous(out):
    # Dirichlet string of length 12. DST avoids a dense eigensystem.
    rows = []
    for m in range(11):
        n = 600*2**m
        h = 12/n
        j = np.arange(1,n)
        w = (2/h)*np.sin(np.pi*j/(2*n))
        f = np.maximum(1-((j*h-.4)/.2)**2,0)**5
        b = dst(f/np.linalg.norm(f),type=1,norm='ortho')
        for law,a in laws(w,h).items():
            scale = np.dot(b*b,a)
            rows.append([m,h,law,scale,*diagnostics(w,a/scale,h)])
    save(out,'string','level h law scale max_A impulse_over_h peak_w phase',rows)
    for law,exponent in [('wave',0),('squared',.5),('polynomial',2/3),
                         ('resolvent',0),('cutoff',0)]:
        values = [r[5] for r in rows if r[2]==law]
        measured = np.log2(values[-1]/values[-4])/3
        print(law, values[0], values[-1], measured)
        assert abs(measured-exponent) < .02


def radial(out):
    sol = profile()
    summaries, pairs = [], []
    # Exact modal samples at fixed times. No time stepping of stiff modes.
    t = np.linspace(0, 2.4, 1921)
    for h in (.02,.01,.005):
        scales = {}
        for wall in (18,12):
            for free in (1,0):
                x,w,U,P = lattice(sol,h,wall,free)
                F = U.T@P
                band = np.full((3,len(x)),-1/h**2)
                band[1] = 1+2/h**2+potential(sol,x,free)
                direct = P.T@solve_banded((1,1),band,P)
                for law,raw in laws(w,h).items():
                    if wall == 18 and free:
                        scales[law] = (F[:,0]**2)@raw
                    scale = scales[law]
                    a = raw/scale
                    rate = w*a
                    A = F.T@(a[:,None]*F)
                    check = np.nan
                    if law in ('wave','resolvent'):
                        target = P.T@P
                        if law == 'resolvent':
                            target += direct
                        check = np.max(abs(A-target/scale))
                        assert check < 1e-8
                    key = [h,wall,free,law]
                    summaries.append([*key,scale,*diagnostics(w,a,h),check])
                    i,j = np.r_[I,I+4],np.r_[J,J+4]
                    coeff = F[:,i]*F[:,j]/w[:,None]
                    values = np.sin(np.outer(t,rate))@coeff
                    if law == 'wave':
                        baseline = values
                    # Upper bounds on high-mode amplitudes and derivatives,
                    # independent of the phases between samples.
                    mask = rate*(t[1]-t[0]) > .5
                    tail = np.abs(coeff[mask])
                    for k,(p,q) in enumerate(zip(i,j)):
                        width = .2 if k < 6 else .15
                        gap = round(.6*(q-p)-2*width,2)
                        early = t < round(.9*gap,6)
                        window = (t >= gap)&(t <= round(gap+.8,6))
                        peak = np.max(abs(baseline[window,k]))
                        assert peak > 1e-6
                        ref = baseline[:,k]
                        y = values[:,k]
                        pairs.append([*key,width,p%4,q%4,gap,A[p,q],
                                      np.max(abs(y[early]))/peak,
                                      np.linalg.norm(y-ref)/np.linalg.norm(ref),
                                      tail[:,k].sum()/peak,tail[:,k]@rate[mask]])
    save(out,'radial','h wall free law scale max_A impulse_over_h peak_w phase check',summaries)
    save(out,'pairs','h wall free law width i j gap slope early_ratio error tail_ratio tail_slope',pairs)


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True,parents=True)
    homogeneous(folder)
    radial(folder)
