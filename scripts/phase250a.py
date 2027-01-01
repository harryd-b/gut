"""Full wave first, then project. Compare support, bands and modular response."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import beta, roots_legendre, spherical_jn, ndtr
from phase249a import table
from phase249bc import chain
from phase184_modular import clock
from scipy.linalg import expm

out=Path(__file__).resolve().parents[1]/'data'/'phase250'
out.mkdir(parents=True,exist_ok=True)
b=.5
norm2=2*np.pi*b**3*beta(1.5,11)
nodes,weights=roots_legendre(24)
x=(nodes+1)/2
w=weights/2


def overlap(r):
    # Cylindrical integration over half the lens. y is squared radius.
    z=r/2+(b-r/2)*x[:,None]
    ymax=b*b-z*z
    y=ymax*x
    f=(1-(y+z*z)/b**2)**5
    g=(1-(y+(z-r)**2)/b**2)**5
    return 2*np.pi*(b-r/2)*(w@((f*g*ymax)@w))/norm2


def supported(d,t):
    r=abs(d-t)
    if r>=1: return np.zeros(2)
    h=overlap(r)
    dh=overlap(r+1e-20j).imag/1e-20
    return np.array([(d-t)*h,-h-r*dh])/(2*d)


def times(d):
    return (.1,d/2,d-1,d-.25,d,d+.25)


def spectrum(cut,dk):
    k=(np.arange(round(cut/dk))+.5)*dk
    a=k*k*(spherical_jn(6,b*k)/(b*k)**6)**2
    return k,a/a.sum()


if __name__=='__main__':
    np.testing.assert_allclose(overlap(0),1,atol=1e-13)
    tab,rate=table(128,32)
    prior=np.genfromtxt(out.parent/'phase249'/'bit.csv',names=True,delimiter=',')
    with (out/'field.csv').open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow('d t cut dk q p low_q low_p high_q high_p error field_success mod_success'.split())
        for d in (8,32,64,128):
            X,Y=chain(tab,1,d)
            G,_=clock(X,Y)
            scale=np.sqrt(X[0,0]/Y[0,0])
            for t in times(d):
                expected=supported(d,t)
                col=expm(G*(rate*t))[:,0]
                mod=ndtr(np.hypot(col[len(X)-2],scale*col[-2]))
                ref=prior[(prior['order']==32)&(prior['spacing']==1)&(prior['d']==d)&(prior['wave_t']==t)]
                if len(ref): np.testing.assert_allclose(mod,ref['success'][0],atol=2e-10,rtol=0)
                for cut,dk in ((128,.004),(256,.002)):
                    k,a=spectrum(cut,dk)
                    waves=a*np.sinc(k*d/np.pi)*np.array([np.cos(k*t),-k*np.sin(k*t)])
                    low=waves[:,k<8].sum(axis=1)
                    high=waves[:,k>=8].sum(axis=1)
                    err=max(abs(low+high-expected))
                    assert err<1e-8,err
                    wr.writerow([d,t,cut,dk,*expected,*low,*high,err,ndtr(np.hypot(*[expected[0],scale*expected[1]])),mod])
