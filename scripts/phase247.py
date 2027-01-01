"""Compare intrinsic modular exchange and an independently timed crossing."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from phase245_wave import probes


def measure(b,d,cut,step):
    X,Y,G,L,_,rates=probes(b,d,cut,step)
    x,y=X[0,0],Y[0,0]
    nu=np.sqrt(x*y)
    eps=np.log1p(1/(nu-.5))
    limit=np.pi/2*(nu+eps*(nu**2-.25))
    # Reflection swaps sites and flips translation tangents.
    modes=[]
    for s in (-1,1):
        U=np.vstack([np.eye(2),np.diag([s,-s])])/np.sqrt(2)
        XY=U.T@X@Y@U
        np.testing.assert_allclose(X@Y@U,U@XY,atol=1e-13)
        eig,V=np.linalg.eig(XY)
        i=np.argmax(abs(V[0]))
        assert abs(V[0,i])>.98
        modes.append(np.log1p(1/(np.sqrt(eig[i])-.5)))
    gap=abs(modes[0]-modes[1])
    beat=np.pi/gap
    F=-L[2,0]*np.sqrt(x)
    A=-G[4:,:4]
    rate=F**2*np.linalg.inv(A)[0,2]
    def transfer(t):
        z=expm(G*t)[:,0]
        return np.hypot(z[2],z[6]*np.sqrt(x/y))
    def connected(scale):
        f=scale*F*np.array([1.,0,1,0])
        return beat*(f@np.linalg.solve(A,f)-(f*f)@np.diag(np.linalg.inv(A)))/2
    np.testing.assert_allclose(connected(2),4*rate*beat,rtol=1e-8)
    for name,c in zip(('even','odd'),rates):
        yield [b,d,cut,step,name,gap,beat,beat/c,beat/(c*d),transfer(beat),
               transfer(c*d),rate*c*d,rate*beat,limit,connected(2)]


if __name__=='__main__':
    dest=Path(__file__).resolve().parents[1]/'data'/'phase247'
    dest.mkdir(exist_ok=True,parents=True)
    with (dest/'exchange.csv').open('w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(('radius d cutoff step clock gap beat wave_time crossings '
                      'right_beat right_cross phase_cross phase_beat limit doubled').split())
        for b in (.5,.75):
            for d in (4,8,16,32,64):
                for cut,step in ((96,.00125),(128,.000625)):
                    rows=list(measure(b,d,cut,step))
                    out.writerows(rows)
                    if cut==128:
                        print(b,d,np.round(rows[0][7:],7))

    # Additional sensitivity check. A radial (1-r^2)^m bump has transform
    # proportional to j_(m+1)(k)/k^(m+1), by radial integration.
    from scipy.special import spherical_jn
    with (dest/'shape.csv').open('w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(['power','step','nu','phase_limit'])
        for m in (3,5,7,9):
            for step in (.00125,.000625):
                k=(np.arange(round(128/step))+.5)*step
                w=k*k*(spherical_jn(m+1,k)/k**(m+1))**2
                w/=w.sum()
                nu=.5*np.sqrt((w@k)*np.sum(w/k))
                phi=np.pi/2*(nu+np.log1p(1/(nu-.5))*(nu**2-.25))
                if m==5:
                    np.testing.assert_allclose(phi,rows[0][-2],atol=1e-7)
                out.writerow([m,step,nu,phi])
