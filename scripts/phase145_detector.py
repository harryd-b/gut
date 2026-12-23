"""Direct line-current smearings versus the thermal completion of C."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad

PI = np.pi
Z = quad(lambda x:np.exp(-1/(1-x*x)),-1,1,epsabs=1e-14,epsrel=1e-14)[0]
TIMES = (0,.25,.5,1,2,4,8)


def bump(x,width):
    u = x/width
    d = np.maximum(1-u*u,1e-15)
    f = np.exp(-1/d)/(width*Z)
    return f,-2*u*f/(width*d*d)


def line(a,b,t,n):
    # Right probe A centred at t. Second probe B centred at zero.
    x,w = roots_legendre(n)
    u,v = t+a*x,b*x
    weights = w*np.exp(-1/(1-x*x))/Z
    weight = weights[:,None]*weights
    h = (u[:,None]-v)/2
    cross = np.sum(weight/np.cosh(h)**2)/(8*PI)
    if abs(t)>=a+b:
        return -np.sum(weight/np.sinh(h)**2)/(8*PI),cross
    edges = np.unique([t-a,t+a,-b,b])
    left,right = edges[0],edges[-1]
    length = np.diff(edges)[:,None]
    p = (edges[:-1,None]+length*(x+1)/2).ravel()
    q = (length*w/2).ravel()
    f,df = bump(p-t,a)
    g,dg = bump(p,b)
    # Polarized Gagliardo integral over the interval. Use derivatives
    # for the diagonal, integrate both exterior tails analytically.
    den = 2*np.sinh((p[:,None]-p)/2)
    np.fill_diagonal(den,1)
    z = ((f[:,None]-f)/den)*((g[:,None]-g)/den)
    np.fill_diagonal(z,df*dg)
    outside = 1/np.expm1(p-left)+1/np.expm1(right-p)
    real = (q@z@q+2*q@(f*g*(outside+1)))/(4*PI)
    return real+0.5j*q@(f*dg),cross


def spectral(a,b,n,times=TIMES):
    # Whole-line trapezoid for the frequency integral. Transform both
    # bumps on the corresponding periodic time grid using real FFTs.
    dw = 16/n
    count = 16*n*n
    dx = 2*PI/(count*dw)
    x = (np.arange(count)-count//2)*dx
    omega = dw*np.arange(int(3600/dw)+1)
    assert len(omega)<count//2
    def transform(width):
        y = np.fft.rfft(np.fft.ifftshift(bump(x,width)[0]))[:len(omega)]*dx
        assert np.max(abs(y.imag))<1e-12
        return y.real
    weights = dw*transform(a)*transform(b)
    weights[0] *= .5
    scale = np.full_like(omega,1/(4*PI**2))
    w = omega[1:]
    scale[1:] = w/(-2*PI*np.expm1(-2*PI*w))
    mid = weights*scale*np.exp(-PI*omega)
    pos,neg = weights*scale,weights*scale*np.exp(-2*PI*omega)
    for t in times:
        phase = np.exp(-1j*omega*t)
        yield t,phase@pos+phase.conj()@neg,2*phase.real@mid


def test(a,b):
    # Simultaneously exchange the probes and reverse the separation.
    previous = {}
    for n in (64,128,256,512,1024):
        passed = True
        for t,rr,rl in spectral(a,b,n):
            raw,cross = line(a,b,t,n)
            rev,exchange = line(b,a,-t,n)
            for label,direct,pred in (('RR',raw,rr),('RL',cross,rl),
                                      ('RR_exchange',rev,rr.conjugate()),
                                      ('LR_exchange',exchange,rl)):
                k = t,label
                scale = max(1,abs(direct))
                err = abs(pred-direct)/scale
                old = previous.get(k)
                change = max(abs(direct-old[0]),abs(pred-old[1]))/scale if old else np.inf
                previous[k] = direct,pred
                ok = err<1e-7 and change<1e-8
                passed &= ok
                yield [a,b,t,label,n,direct.real,direct.imag,pred.real,pred.imag,
                       err,change if old else '',int(ok)]
        if passed and n>=256:
            print(a,b,'converged',n,flush=True)
            return
    print(a,b,'UNRESOLVED',flush=True)


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True,parents=True)
    tag = sys.argv[2]
    choices = {'dev':[(.25,.25),(.25,.5),(.5,.5)],'hold':[(.25,1),(.5,1),(1,1)]}
    with (folder/('detector_'+tag+'.csv')).open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('width1 width2 t pair order line_real line_imag spec_real spec_imag error change passed'.split())
        for a,b in choices[tag]:
            writer.writerows(test(a,b))
