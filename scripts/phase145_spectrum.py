"""Fourier and Gram checks independent of the detector integration."""
from pathlib import Path
import csv
import sys
import mpmath as mp
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def check(digits):
    mp.mp.dps = digits
    cutoff,n = (106,40) if digits==50 else (192,64)
    x,w = mp.gauss_quadrature(n,'legendre')
    C = lambda t: 1/mp.cosh(t/2)**2
    quadrature = [(a+1+x[j],w[j]*C(a+1+x[j])/mp.pi) for a in range(0,cutoff,2) for j in range(n)]
    tail = 4*mp.exp(-cutoff)/mp.pi
    rows = {}
    for value in ('0','.1','.5','1','2','4','8'):
        f = mp.mpf(value)
        exact = 2*f/mp.sinh(mp.pi*f) if f else 2/mp.pi
        integral = mp.fsum(y*mp.cos(f*t) for t,y in quadrature)
        assert abs(exact-integral)<mp.mpf('1e-36')
        for sign in ([1,-1] if f else [1]):
            v = sign*f
            m = exact/(8*mp.pi)
            r,l = mp.exp(mp.pi*v)*m,mp.exp(-mp.pi*v)*m
            assert max(abs(r-l-v/(2*mp.pi)),abs(r*l-m*m),abs(l-r*mp.exp(-2*mp.pi*v)))<mp.mpf('1e-38')
            rows['frequency',str(float(v))] = [exact,integral,abs(integral-exact),tail,r,l,m]
    times = list(map(mp.mpf,('.25','.5','1','2','4','8')))
    for size in range(2,7):
        for label,kernel in [('ordinary',lambda x,y:C(x-y)),('reflection',lambda x,y:C(x+y)),
                             ('single',lambda x,y:mp.exp(-x-y)),
                             ('mixture',lambda x,y:(mp.exp(-x-y)+mp.exp(-2*(x+y)))/2)]:
            mat = mp.matrix([[kernel(x,y) for y in times[:size]] for x in times[:size]])
            low = mp.eigsy(mat,eigvals_only=True)[0]
            rows[label,str(size)] = [low,mp.det(mat)]
    return rows


def plot(folder):
    x = np.linspace(-3,3,601)
    y = 2/np.pi/np.sinc(1j*x).real
    cross = y/(8*np.pi)
    fig,ax = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    ax[0].plot(x,y,color='#126955',lw=2)
    ax[0].fill_between(x,0,y,where=x<=0,color='#126955',alpha=.2)
    ax[0].set_title('Geometric correlation')
    ax[0].set_ylabel('Spectral density')
    ax[1].plot(x,np.exp(np.pi*x)*cross,label='Right',color='#145781')
    ax[1].plot(x,np.exp(-np.pi*x)*cross,label='Left',color='#bb541e')
    ax[1].plot(x,cross,label='Opposite regions',color='#126955',lw=2)
    ax[1].legend(frameon=False,loc='upper center')
    ax[1].set_title('Oriented current in common dilation time')
    for a in ax:
        a.set(xlim=(-3,3),ylim=(0,None),xlabel='Signed dimensionless frequency')
        a.axvline(0,lw=.7,color='#666666',ls='--')
        a.grid(axis='y',alpha=.2)
    fig.savefig(folder/'spectra.png',dpi=150)
    plt.close(fig)


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True,parents=True)
    lo,hi = check(50),check(90)
    with (folder/'spectral.csv').open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('digits w exact quadrature error tail_bound right left cross'.split())
        for data,digits in ((lo,50),(hi,90)):
            for key,vals in data.items():
                if key[0]=='frequency':
                    writer.writerow([digits,key[1],*[mp.nstr(v,32) for v in vals]])
    with (folder/'gram.csv').open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('kernel size min50 min90 det90 sensitivity negative'.split())
        for key,(eig,det) in [(k,v) for k,v in hi.items() if k[0]!='frequency']:
            e = max(abs(eig-lo[key][0]),mp.mpf('1e-45'))
            negative = eig < -10*e
            assert negative == (key[0]=='reflection')
            writer.writerow([*key,*[mp.nstr(v,28) for v in (lo[key][0],eig,det,e)],int(negative)])
    plot(folder)
    print('reflection 2x2 determinant',float(hi['reflection','2'][1]))
