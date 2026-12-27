"""Bulk Gaussian dispersion and real-space covariance blocks."""
from pathlib import Path
from math import pi, factorial
import csv
import numpy as np
from scipy.special import beta, poch
from phase245_wave import probes

OUT=Path(__file__).resolve().parents[1]/'data'/'phase249'
OUT.mkdir(parents=True,exist_ok=True)
b=.5
C=b**3*beta(1.5,6)**2/(2*pi*beta(1.5,11))


def table(n,order):
    X,Y,_,_,h,conv=probes(b,8,128,.000625)
    tab=np.zeros((2,n+1,2,2))
    tab[:,0]=[X[:2,:2],Y[:2,:2]]
    r=np.arange(1,n+1,dtype=float)
    for j in range(order):
        moment=sum(b**(2*j)*poch(1.5,i)/poch(7.5,i)*poch(1.5,j-i)/poch(7.5,j-i)
                   * (factorial(2*j+1)/(factorial(2*i+1)*factorial(2*(j-i)+1)))
                   for i in range(j+1))
        a=2*j+2
        for idx,p,scale in [(0,a,1),(1,a+2,-a*(a-1))]:
            v=C*moment/(2*j+1)*scale*r**(-p)
            tab[idx,1:,0,0]+=v
            tab[idx,1:,0,1]-=p*v/(r*h)
            tab[idx,1:,1,0]+=p*v/(r*h)
            tab[idx,1:,1,1]-=p*(p+1)*v/(r*h)**2
    np.testing.assert_allclose(tab[:,8],[X[:2,2:],Y[:2,2:]],atol=5e-9)
    return tab,conv[0]


def bands(tab,rate,s,n):
    # Subtract the exact 1/j^2 piece and sum it analytically.
    m=n//2-1
    a=tab[:,s:s*(m+1):s].copy()
    a[0,:,0,0]-=C/(s*np.arange(1,m+1))**2
    u=np.zeros((2,n,2,2))
    u[:,0]=tab[:,0]
    u[:,1:m+1]=a
    u[:,-m:]=a[:,::-1].swapaxes(2,3)
    X,Y=np.fft.rfft(u,axis=1)
    q=np.linspace(0,pi,n//2+1)
    X[:,0,0]+=C/s**2*(pi**2/3-pi*q+q*q/2)
    L=np.linalg.cholesky(X)
    nu=np.sqrt(np.linalg.eigvalsh(L.conj().transpose(0,2,1)@Y@L))
    assert nu.min()>.5
    w=rate*np.log1p(1/(nu-.5))
    v=s*np.gradient(w,q,axis=0,edge_order=2)
    cusp=rate*pi*C*Y[0,0,0].real/(2*s*np.sqrt((X[0,0,0]*Y[0,0,0]).real)*((X[0,0,0]*Y[0,0,0]).real-.25))
    np.testing.assert_allclose(max(abs(v[0])),cusp,rtol=.0001)
    return q,w,v,cusp


if __name__=='__main__':
    obs=np.genfromtxt(OUT.parent/'phase248'/'timing.csv',delimiter=',',names=True)
    with (OUT/'speeds.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('grid order spacing band omega0 omega_pi peak_q vmax cusp arrival_speed'.split())
        for n,order in ((4096,16),(16384,32)):
            tab,rate=table(2*n,order)
            for s in (1,2,4):
                rows=obs[(obs['spacing']==s)&(obs['cut']==128)&(obs['d']>=32)]
                speed=96/(rows['t10'][-1]-rows['t10'][0])
                q,w,v,cusp=bands(tab,rate,s,n)
                for j in range(2):
                    i=np.argmax(abs(v[:,j]))
                    row=[n,order,s,j,w[0,j],w[-1,j],q[i],abs(v[i,j]),cusp,speed]
                    print(*np.round(row,7))
                    out.writerow(row)
                if n==16384:
                    np.savetxt(OUT/f'bands{s}.csv',np.column_stack((q,w,v))[::32],delimiter=',',
                               header='q,w0,w1,v0,v1',comments='',fmt='%.12g')
