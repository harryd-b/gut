"""Fixed-width Gaussian probes along the line between two endpoints."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import spherical_jn
from scipy.linalg import expm
from scipy.optimize import brentq, minimize_scalar
from phase245_wave import probes

OUT=Path(__file__).resolve().parents[1]/'data'/'phase248'


def blocks(cut,dk):
    k=(np.arange(round(cut/dk))+.5)*dk
    p=2*k
    w=k*k*(spherical_jn(6,k)/k**6)**2
    w/=w.sum()
    h=np.sqrt(w@(p*p)/3)
    X,Y,G,L,_,rates=probes(.5,8,cut,dk)
    tab=np.empty((2,129,2,2))
    tab[:,0]=[X[:2,:2],Y[:2,:2]]
    weights=np.array([w/p/2,w*p/2,w])
    for d in range(1,129):
        z=p*d
        j=np.sin(z)/z
        v=(j-np.cos(z))/z
        a,b,c=(weights@np.array([j,p*v/h,(p/h)**2*(j-2*v/z)]).T).T
        assert max(abs(a[2]),abs(b[2]),abs(c[2]))<2e-8
        tab[:,d]=np.array([[a[:2],-b[:2]],[b[:2],c[:2]]]).transpose(2,0,1)
    np.testing.assert_allclose(tab[:,8],[X[:2,2:],Y[:2,2:]],atol=1e-12)
    return tab,rates[0]


def run(tab,rate,d,spacing,dt):
    sites=np.arange(0,d+1,spacing or d)
    delta=sites[None,:]-sites[:,None]
    blocks=tab[:,abs(delta)]
    blocks[:,delta<0]=blocks[:,delta<0].swapaxes(-1,-2)
    X,Y=blocks.transpose(0,1,3,2,4).reshape(2,2*len(sites),-1)
    L=np.linalg.cholesky(X)
    sq,U=np.linalg.eigh(L.T@Y@L)
    nu=np.sqrt(sq)
    assert nu.min()>.50000001
    freq=rate*np.log1p(1/(nu-.5))
    S=L@U
    T=np.linalg.inv(S)
    # q=S cos(eps t) T q0, p=-T^t nu sin(eps t) T q0.
    q=S[-2]*T[:,0]
    p=-T[:,-2]*nu*T[:,0]*np.sqrt(X[0,0]/Y[0,0])
    def amp(t):
        return np.hypot(np.cos(t*freq)@q,np.sin(t*freq)@p)
    if d in (8,32,128):
        from phase184_modular import clock
        G,_=clock(X,Y)
        z=expm(G*rate*d)[:,0]
        np.testing.assert_allclose(amp(d),np.hypot(z[len(X)-2],z[-2]*np.sqrt(X[0,0]/Y[0,0])),atol=1e-9)
        np.testing.assert_allclose(p@freq,G[-2,0]*rate*np.sqrt(X[0,0]/Y[0,0]),atol=1e-11)
    times=np.arange(round(40*d/dt)+1)*dt
    y=np.empty_like(times)
    for i in range(0,len(times),1024):
        a=times[i:i+1024,None]*freq
        y[i:i+1024]=np.hypot(np.cos(a)@q,np.sin(a)@p)
    arrivals=[]
    for level in (.05,.1,.2):
        idx=np.flatnonzero(y>=level)
        arrivals.append(brentq(lambda t:amp(t)-level,times[idx[0]-1],times[idx[0]]) if len(idx) else np.nan)
    def peak(i):
        if i==len(times)-1: return times[i],y[i]
        opt=minimize_scalar(lambda t:-amp(t),bounds=(times[i-1],times[i+1]),method='bounded')
        return opt.x,-opt.fun
    peaks=np.flatnonzero((y[1:-1]>=.1)&(y[1:-1]>y[:-2])&(y[1:-1]>=y[2:]))+1
    first=peak(peaks[0]) if len(peaks) else (np.nan,np.nan)
    beat=np.pi/np.diff(np.sort(freq[np.argsort(abs(q))[-2:]]))[0] if not spacing else np.nan
    # Additional held-source diagnostic, same isolated one-rms force as 246.
    local_nu=np.sqrt(X[0,0]*Y[0,0])
    F2=Y[0,0]*np.log1p(1/(local_nu-.5))**2
    compliance=np.sum(S[-2]*S[0]/(nu*freq))
    held_rate=rate**2*F2*compliance
    if d in (8,32,128):
        direct=rate*F2*np.linalg.inv(-G[len(X):,:len(X)])[-2,0]
        np.testing.assert_allclose(held_rate,direct,rtol=1e-7,atol=1e-12)
    return [spacing,d,len(sites),rate,nu.min(),p@freq,amp(d),*arrivals,*first,*peak(y.argmax()),beat,held_rate*d,held_rate*arrivals[1]]


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    with (OUT/'timing.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('cut dk dt spacing d sites calibration min_nu slope at_d t05 t10 t20 first_t first_amp max_t max_amp pair_beat phase_d phase_t10'.split())
        for cut,dk,dt in ((96,.00125,.05),(128,.000625,.025)):
            tab,rate=blocks(cut,dk)
            for spacing in (0,4,2,1):
                for d in (8,16,32,64,128):
                    row=run(tab,rate,d,spacing,dt)
                    writer.writerow([cut,dk,dt,*row])
                    f.flush()
                    print(spacing,d,np.round(row[7:12],5),flush=True)
