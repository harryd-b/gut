"""Leading translation-mode coefficient from the isolated probe spectra."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import spherical_jn
from scipy.integrate import simpson

OUT=Path(__file__).resolve().parents[1]/'data'/'phase245'


def limit(radius):
    p=np.linspace(0,200/radius,40001)
    f=np.full_like(p,1./135135)  # j6(z)/z^6 at zero
    z=p[1:]*radius
    f[1:]=spherical_jn(6,z)/z**6
    def moment(n):
        return simpson(p**n*f*f,x=p)
    norm=moment(2)
    h2=moment(4)/(3*norm)
    X0,Y0=moment(1)/(2*norm),moment(3)/(2*norm)
    X1,Y1=Y0/(3*h2),moment(5)/(6*norm*h2)
    def square(t):
        return np.log1p(1/(np.sqrt(t)-.5))**2
    diff=(square(X1*Y1)-square(X0*Y0))/(X1*Y1-X0*Y0)
    return diff*Y0*f[0]**2/(norm*h2)


if __name__=='__main__':
    with (OUT/'wave.csv').open() as stream:
        samples=list(csv.DictReader(stream))
    with (OUT/'limit.csv').open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(['radius','d','predicted_d3','measured_d3','relative_error'])
        for r in samples:
            if r['cutoff']!='128' or r['sign']!='1':
                continue
            d=float(r['d'])
            expected=limit(float(r['radius']))
            actual=d**3*float(r['modular_accel'])
            error=abs(actual/expected-1)
            w.writerow([r['radius'],d,expected,actual,error])
            if d==16:
                print(expected,actual,error)
                assert error<.002
