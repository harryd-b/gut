"""Spectral derivatives of the Phase 150 signed commutator response."""
import csv
from pathlib import Path
from phase150_core import np, pi, panels, mehler, pulse, spec

OUT=Path(__file__).resolve().parents[1]/'data'/'phase245'


def rates(c,gshift,n,cut):
    r=.125
    z=1-(np.sinh(r)/np.sinh(c))**2
    w,q=panels(n,cut,4)
    F=mehler(z,w,n)
    phase=F/abs(F)
    f,u=pulse(c,r,-c,.05,w,n,phase)
    g,v=pulse(c,r,c+gshift,.05,w,n,phase)
    coef=q*w*(f.conj()*g+u.conj()*v)/(2*pi)
    step=-2j*pi*w
    return [np.imag(np.sum(coef*step**k)) for k in range(3)]


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[]
    for c in (.35,.7,1.4,2.8):
        for offset in (-.02,0.,.02):
            for n,cut in [(64,16),(96,24),(128,32),(128,48),(192,96),(256,128),(320,160)]:
                x,b,a=rates(c,offset,n,cut)
                rows.append([2*c,offset,n,cut,x,b,a,(2*c)**2*a])
            assert abs(x)<1e-7 and abs(a-rows[-2][6])<.1
    with (OUT/'windows.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('log_distance offset order cutoff initial slope curvature scaled'.split())
        w.writerows(rows)
    h=1e-4
    y=spec(.35,.125,128,48,np.array([-h,0,h]),gshift=.02)[6]
    x,b,a=rates(.35,.02,128,48)
    np.testing.assert_allclose([(y[2]-y[0])/(2*h),(y[2]-2*y[1]+y[0])/h**2],
                               [b,a],rtol=2e-5,atol=1e-5)


if __name__=='__main__':
    run()
