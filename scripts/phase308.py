"""Correlated Gaussian modular flow in a locally dressed winding register."""
from pathlib import Path
import csv
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1]/'data'/'phase308'
out.mkdir(parents=True, exist_ok=True)
P = 2.


def save(name, rows):
    with (out/(name+'.csv')).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def lam(k):
    return 4*np.sin(k/2)**2


def norm(n, mass, h):
    # Antiperiodic three-torus. Accumulate in slices.
    a = lam(2*np.pi*(np.arange(n)+.5)/n)
    xy = a[:,None]+a[None,:]
    return sum(np.mean(1/(mass**2+(xy+z)*(1+h*(xy+z)))) for z in a)/n


def branch(k, W, mass=0., h=0., p=P):
    l = lam(k)
    Q = 1/(W*(mass**2+l*(1+h*l)))
    nu = np.sqrt(Q*p)
    assert np.all(nu>.5)
    w = 2*np.arctanh(.5/nu)
    T = w*np.sqrt(Q/p)
    V = w*np.sqrt(p/Q)
    thermal = .5/np.tanh(.5*np.sqrt(T*V))
    assert np.max(abs(thermal*np.sqrt(T/V)/Q-1))<1e-9
    assert np.max(abs(thermal*np.sqrt(V/T)/p-1))<1e-9
    return w,T,V


def propagation(W):
    n = 4096
    k = np.fft.fftfreq(n)*2*np.pi
    w,T,V = branch(k[1:],W)
    w = np.r_[0,w]
    T = np.r_[1/P,T]
    speed = np.sqrt(W/P)
    group = np.gradient(w[:n//2],2*np.pi/n)
    rows = []
    for time in (0,20,60,120,240):
        # d/dt of the response to a momentum impulse
        profile = np.fft.ifft(T*np.cos(w*time)).real
        ahead = int(np.ceil(max(group)*time))+8
        rows.append(dict(time=time,peakSite=np.argmax(abs(profile[:n//2])),
                         peak=max(abs(profile)),aheadFrom=ahead,
                         maxAhead=max(abs(profile[ahead:n//2])),groupMax=max(group)))
    save('front',rows)
    assert abs(group[0]/speed-1)<.001 and abs(np.fft.ifft(T)[1])>1e-5
    return profile[:145],speed,max(group)


def clock(W):
    rows = []
    for n in (64,128,256):
        L = 2*np.eye(n)-np.eye(n,k=1)-np.eye(n,k=-1)
        L[0,-1] = L[-1,0] = 1
        for label, p in [('base',np.full(n,P)),('slow',np.full(n,4*P)),
                         ('slab',np.repeat([P,4*P],n//2))]:
            # Mass-normalised canonical variables, diagonal momentum covariance.
            D = np.sqrt(p)
            inv = W*L/D[:,None]/D[None,:]
            d,U = np.linalg.eigh(inv)
            w = 2*np.arctanh(.5*np.sqrt(d))
            T = (U@(np.diag(w/np.sqrt(d)))@U.T)/D[:,None]/D[None,:]
            V = (U@(np.diag(w*np.sqrt(d)))@U.T)*D[:,None]*D[None,:]
            Q = np.linalg.inv(W*L)
            err = np.max(abs(T*p[None,:]-Q@V))
            assert err<1e-9
            kick = np.eye(n)[:,n//4]
            t = 25.
            exact = (U@((np.sin(w*t)/np.sqrt(d))*(U.T@(kick/D))))/D
            if n==64:
                zero = np.zeros_like(T)
                direct = expm(t*np.block([[zero,T],[-V,zero]]))[:n,n:]@kick
                assert max(abs(exact-direct))<1e-9
            if label!='slab':
                assert abs(w[0]*n/np.pi/np.sqrt(W/p[0])-1)<.001
            rows.append(dict(n=n,clock=label,firstTimesN=w[0]*n,secondTimesN=w[1]*n,
                             peakAt25=np.argmax(abs(exact)),stationarityError=err))
    save('clock',rows)


def winding(k):
    # Stereographic hedgehog of radius one, angular integral performed.
    return quad(lambda r:16/np.pi*r*r/(1+r*r)**3*np.sinc(k*r/np.pi),
                0,np.inf,epsabs=1e-10,epsrel=1e-10,limit=400)[0]


def probe(W,M):
    rows = []
    moving = []
    assert abs(winding(0)-1)<1e-9
    for k in (.01,.1,.4):
        f = winding(k)
        w,T,V = branch(k,W)
        for velocity in (0.,.1,.2):
            z = k*velocity
            dt = 1e-4
            derivative = f*(np.exp(-1j*z*dt)-np.exp(1j*z*dt))/(2*dt)
            err = abs(derivative+1j*k*velocity*f)
            assert err<1e-9
            # Harmonic solution to qdot=T p, pdot=-V q + density.
            amp = np.linalg.solve([[-1j*z,-T],[V,-1j*z]],[0,f])[0]
            assert abs(amp*(w*w-z*z)-T*f)<1e-9
            moving.append(dict(k=k,velocity=velocity,continuityError=err,
                               relativeResponse=amp.real*V/f))
    save('moving',moving)
    for angle in (0,30,45,60,90):
        a = np.deg2rad(angle)
        R = np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
        for k in (.1,.01,.001,.0001):
            form = winding(k)
            assert abs(form-(1+k)*np.exp(-k))<1e-9
            low = branch(k,W)
            high = branch(k,M,1.)
            V = (R*np.array([low[2],high[2]]))@R.T
            src = np.array([form,0])
            residue = lam(k)*src@np.linalg.solve(V,src)
            slope = low[0]/k
            fraction = W*residue
            finite = lam(k)*form**2*(np.cos(a)**2/low[2]+np.sin(a)**2/high[2])
            assert abs(residue-finite)<1e-7
            if k==.0001:
                assert abs(fraction-np.cos(a)**2)<1e-6
            rows.append(dict(angle=angle,k=k,form=form,fraction=fraction,
                             residue=residue,phase=residue/(4*np.pi*slope),
                             limitError=fraction-np.cos(a)**2))
    save('probe',rows)
    return rows


def dressing(W):
    # Condition on two Clifford eigenvalues. Canonical displacement in each sector.
    L = np.array([[2.,-1.],[-1.,2.]])
    d,U = np.linalg.eigh(L)
    w,t,v = branch(2*np.arcsin(np.sqrt(d)/2),W)
    T,V = (U*t)@U.T,(U*v)@U.T
    A = np.block([[0*T,T],[-V,0*T]])
    rows = []
    for g in (0.,.3,1.):
        for signs in ([1,1],[1,-1],[-1,1],[-1,-1]):
            shift = np.r_[0.,0.,g*np.array(signs)]
            B = np.zeros((5,5))
            B[:4,:4],B[:4,4] = A,-A@shift
            kick = np.array([0.,0.,1.,0.])
            final = expm(3*B)@np.r_[shift+kick,1.]
            error = max(abs(final[:4]-shift-expm(3*A)@kick))
            assert error<1e-9
            rows.append(dict(g=g,left=signs[0],right=signs[1],response=final[1],error=error))
    save('dressing',rows)


def main():
    rows = []
    for n in (32,64,128):
        for mass,h in [(0,0),(0,.1),(1,0)]:
            W = norm(n,mass,h)
            wmin = branch(.0001,W,mass,h)[0]
            nuMin = np.sqrt(P/(W*(mass**2+12*(1+12*h))))
            assert nuMin>.5
            if not mass:
                assert abs(wmin/.0001/np.sqrt(W/P)-1)<.001
            rows.append(dict(n=n,mass=mass,h=h,W=W,nuLower=nuMin,
                             speed=np.sqrt(W/P) if not mass else 0,
                             gap=branch(0,W,mass,h)[0] if mass else 0))
    save('volume',rows)
    W,H,M = [r['W'] for r in rows[-3:]]
    dressing(W)
    profile,c,vmax = propagation(W)
    clock(W)
    points = probe(W,M)
    fig,axes = plt.subplots(1,3,figsize=(12,3.55),layout='constrained')
    k = np.linspace(.00001,np.pi,501)
    for args,label,color in [((W,0,0),'Gapless','#136d70'),((H,0,.1),'Modified links','#b84920'),
                             ((M,1,0),'Gapped','#605793')]:
        axes[0].plot(k,branch(k,*args)[0],label=label,color=color)
    axes[0].legend(frameon=False,fontsize=8)
    axes[0].set(xlabel='Wave number',ylabel='Modular frequency',title='Collective modes')
    axes[1].plot(profile,color='#136d70')
    axes[1].axvline(240*vmax,ls='--',color='#b84920',label='Max group speed × time')
    axes[1].legend(frameon=False,fontsize=8)
    axes[1].set(xlabel='Distance in sites',ylabel='Velocity response',title='Plane impulse at time 240')
    axes[2].plot([r['angle'] for r in points if r['k']==.0001],
                 [r['phase'] for r in points if r['k']==.0001],'o-',color='#605793')
    axes[2].set(xlabel='Correlation axis (degrees)',ylabel='Conditional phase',title='Fixed winding probe')
    for ax in axes:
        ax.spines[['right','top']].set_visible(False)
        ax.grid(alpha=.15)
    fig.savefig(out/'flow.png',dpi=150)
    print('Checks passed',c,vmax)


if __name__=='__main__':
    main()
