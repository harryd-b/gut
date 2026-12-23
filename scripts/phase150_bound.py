"""Post-freeze analytic bounds. No fit or quadrature."""
import csv,sys
from math import pi,asin,sin,acos,sinh,sqrt,exp
from pathlib import Path


def limits(c,r):
    z=1-(sinh(r)/sinh(c))**2
    h=acos(1-2*z)/2
    p=1-2/pi*asin(sin(h/2)/sin(h))
    q=.25
    D=(2+4/sqrt(z))*pi/(p*h)
    m2=32*pi**2/(p*p*h**3)
    norm=sqrt(.5*q*sqrt(2*sinh(c+.075))*sqrt(2*q*4*q*exp(c+.075)/.075))
    bound=q/(D*.5+sqrt(m2)*norm)
    return c,r,z,p,D,m2,norm,bound


if __name__=='__main__':
    with (Path(sys.argv[1])/'monotone.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('centre radius z weight D_upper second_upper norm_upper delay_lower'.split())
        for c,r in [(.35,.10),(.42,.115)]:
            out.writerow(limits(c,r))
