"""Supplementary direct circle quadrature on disk charts, not a global mesh."""
import csv
from pathlib import Path
import sys
import numpy as np


def probe(count, s, coeff):
    u = np.exp(2j*np.pi*np.arange(count)/count)
    r = np.tanh(s/2)
    z = r*u
    v = (1-r*r)*u/2
    # Analytic local one-form with a non-polynomial part and arbitrary frame.
    f = np.polynomial.polynomial.polyval(z,coeff)*v/(1-.7j*z)
    f0 = coeff[0]*u/2
    C = 1-r*r
    p1,p2 = np.fft.fft(f)/count,np.fft.fft(f*f)/count
    b1,b2 = np.fft.fft(f0)/count,np.fft.fft(f0**2)/count
    errors = [abs(p1[1]-C*b1[1]),abs(p2[2]-C**2*b2[2]),abs(p2[1]),abs(p2[-1])]
    real_square = np.fft.fft(f.real**2)/count
    if s==0:
        errors.append(abs(real_square[2]-p2[2]/4))
    if max(errors)>1e-11:
        raise ValueError(errors)
    return [count,s,abs(coeff[0]),C,C*C,*errors[:4],abs(p1[2])]


if __name__=='__main__':
    rows = []
    for n in (256,1024):
        for s in (-4,-2,-1,0,1,2,4):
            for coeff in ([1+.4j,.6-.5j,-.2j],[0,.3j,1+.2j]):
                rows.append(probe(n,s,coeff))
    with (Path(sys.argv[1])/'harmonic.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('angles s base C1 C2 first_error second_error lower_plus lower_minus first_into_second'.split())
        writer.writerows(rows)
