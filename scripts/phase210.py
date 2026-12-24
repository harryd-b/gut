"""Static interaction relative to one free reference wave, hbar=c=1."""
from pathlib import Path
import sys
import numpy as np
from phase161 import save
from phase207 import eye, rule
from phase209 import projection, planes


def reference(d, n):
    # First Fourier eigenmode of the massless sigma wave on a 2 pi d ring.
    dx = 2*np.pi*d/n
    u = np.cos(2*np.pi*np.arange(n)/n)
    Lu = (2*u-np.roll(u,1)-np.roll(u,-1))/dx**2
    return np.sqrt((u @ Lu)/(u @ u))


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    ratios,lattices = [],[]
    for n in (128,256,512):
        _,_,C = projection(n)
        s,w = rule(96)
        for d in (2,4,8,16,32):
            overlap,force = planes(C,d,eye,eye[2],96)
            wave = reference(d,n)
            # Average the exterior unit potential over a shell of radius .75.
            # All shells in the second round core give the same mean.
            G = w @ (1/np.sqrt(d*d+.75**2-1.5*d*(2*s-1)))/(4*np.pi)
            for Q in (1.,np.sqrt(2*np.pi)):
                for lam in (1.,2.):
                    q = Q/np.sqrt(2*np.pi)
                    g = np.sqrt(2*np.pi*lam)*Q
                    # Dummy common even interaction must cancel in the sign test.
                    even = .25/d
                    same = even+lam*Q**2*overlap
                    opposite = even-lam*Q**2*overlap
                    V = (same-opposite)/2
                    assert np.isclose(V,2*np.pi*lam*q**2*overlap,rtol=1e-12,atol=0)
                    assert np.isclose(V,g**2*G,rtol=1e-7,atol=0)
                    assert abs(d*force/overlap-1) < 1e-6
                    assert np.isclose(V/wave,(7*V)/(7*wave))
                    ratios.append([n,d,Q,lam,wave,V,V/wave,d*V,d*g*g*G])
    for R in (np.sqrt(2*np.pi),1.,np.sqrt(2.),np.sqrt(3.),1/np.sqrt(3.)):
        for site in (1,2,3):
            q = site/R
            Q = np.sqrt(2*np.pi)*q
            twist = np.exp(.5j*Q**2)
            assert abs(twist-np.exp(1j*np.pi*q*q)) < 1e-12
            lattices.append([R,site,q,Q,Q**2/2,twist.real,twist.imag,abs(twist+1)<1e-12])
    save(out,'ratios','grid d Q lambda wave abs_V ratio continuum_ratio Maxwell_check',ratios)
    save(out,'lattices','R site q Q ratio_per_lambda twist_re twist_im minus_one',lattices)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
