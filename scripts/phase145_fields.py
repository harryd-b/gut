"""Classical fourth moments and conditional detector-law controls."""
from pathlib import Path
import sys
import csv
import numpy as np
from scipy.integrate import solve_ivp
from phase143_sample import Field,sites,shapes
from phase145_detector import bump,TIMES


def predictions(lam):
    t = np.array(TIMES)
    C = 1/np.cosh(t/2)**2
    for j,k in enumerate(lam):
        u = 1e-6
        sol = solve_ivp(lambda s,y:[y[1],-k*y[0]-y[1]/np.tanh(s)],(u,8),
                        [1-k*u*u/4,-k*u/2],t_eval=t[1:],method='DOP853',
                        rtol=1e-12,atol=1e-14)
        assert sol.success
        D = np.r_[1,2*(sol.y[0]+sol.y[1]/(k*np.tanh(t[1:])))]
        for s,c,d in zip(t,C,D):
            yield [j+1,k,s,c,d,(c+d)/2]


def moments(x,w):
    # For columns of a real random vector, compare scalar and mixed
    # moments after RMS normalization. Gaussian null uses the actual covariance.
    y = x/np.sqrt(w@(x*x))
    cov = y.T@(w[:,None]*y)
    fourth = (y*y).T@(w[:,None]*(y*y))
    return fourth,cov


def observe(a,d,level,widths):
    x,w = sites(d,level)
    g = a.sample(x)
    q = np.eye(7)
    coeff = np.array([*q,*[(q[i]+q[j])/np.sqrt(2) for i in range(4) for j in range(4,7)]]).T
    # Analytic uniform direction average at a single point.
    h = g@coeff
    h /= np.sqrt(w@abs(h)**2/2)
    cov = (h.conj().T@(w[:,None]*h)).real/2
    fourth = ((abs(h)**2).T@(w[:,None]*abs(h)**2)*2+
              ((h*h).conj().T@(w[:,None]*h*h)).real)/8
    yield 0,0,0,fourth,cov
    # Even bump smearing preserves oddness under velocity reversal.
    # Use half the circle for the even moments. Both signs of time enter.
    extent = max(widths)
    phi = np.exp(2j*np.pi*np.arange(16)/32)
    signals = np.zeros((len(widths),2,len(x),16,7))
    for j in range(1-int(64*extent),int(64*extent)):
        t = j/64
        y = np.vstack([a.observe(batch[:,None],phi,t)
                       for batch in np.array_split(x,len(x)//128)]).reshape(len(x),16,7)
        for k,r in enumerate(widths):
            if abs(t)>=r:
                continue
            weight = bump(np.asarray(t),r)[0]/64
            signals[k,1] += weight*y
            if j%2==0:
                signals[k,0] += 2*weight*y
    for r,ys in zip(widths,signals):
        for i,step in [(0,1),(1,2),(1,1)]:
            v = ys[i,:,::step].reshape(-1,7)@coeff
            yield r,32*(i+1),32//step,*moments(v,np.repeat(w,16//step)*step/16)


def setup(cache,name,d,depth,ref):
    a = Field(name,d,depth,cache,True)
    a.grad[:,:4] /= a.rms
    a.grad[:,4:] /= np.sqrt(a.lam/(8*np.pi))
    x,w = sites(d,3)
    v = a.sample(x)[:,4:]
    if ref is not None:
        cross = (v.conj().T@(w[:,None]*ref)).real/2
        R = np.diag(np.sign(cross.diagonal()))
        if name=='O':
            u,_,vt = np.linalg.svd(cross[:2,:2])
            R[:2,:2] = u@vt
        assert min(np.diag(R.T@cross))>.95
        a.grad[:,4:] = a.grad[:,4:]@R
    return a,v


def run(cache,folder,name,d,tag):
    widths = {'dev':(.25,.5),'width':(1.,),'rep':(.25,.5,1.)}[tag]
    ref = None
    with (folder/(name+'_'+tag+'_fields.csv')).open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('mesh sites width time_grid angles i j fourth cov wick residual'.split())
        for depth in (5,6,7):
            a,v = setup(cache,name,d,depth,ref)
            if ref is None:
                ref = v
            if depth==6:
                with (folder/(name+'_gradient.csv')).open('w',newline='') as f:
                    out = csv.writer(f,lineterminator='\n')
                    out.writerow('index lambda t harmonic exact mixture'.split())
                    out.writerows(predictions(a.lam))
            for level in (3,4):
                for r,grid,n,m,c in observe(a,d,level,widths):
                    for i in range(19):
                        for j in range(i,19 if i<7 else i+1):
                            if j>=7 and i!=j:
                                continue
                            wick = 1+2*c[i,j]**2
                            writer.writerow([depth,8*4**level,r,grid,n,i,j,m[i,j],c[i,j],wick,m[i,j]-wick])
                print(name,depth,level,'marginal range',np.diag(m).min(),np.diag(m).max(),flush=True)
                stream.flush()


if __name__ == '__main__':
    cache,folder = map(Path,sys.argv[1:3])
    folder.mkdir(exist_ok=True,parents=True)
    tag = sys.argv[3]
    for name,d in shapes():
        if name in sys.argv[4:]:
            run(cache,folder,name,d,tag)
