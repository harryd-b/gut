"""Conditional 3D analogue. The scalar pulse carries no winding."""
import csv
from pathlib import Path
import numpy as np
from scipy.special import spherical_jn
from scipy.linalg import expm
from phase184_modular import clock

OUT=Path(__file__).resolve().parents[1]/'data'/'phase245'


def probes(width,d,cut,step):
    # Dimensionless k = physical wave number times support radius.
    k=(np.arange(round(cut/step))+.5)*step
    w=k**2*(spherical_jn(6,k)/k**6)**2
    w/=sum(w)
    p=k/width
    h=np.sqrt(w@(p**2)/3)
    z=p*d
    j0=spherical_jn(0,z)
    j1=spherical_jn(1,z)
    def matrix(power):
        v=w*p**power
        local=np.diag([v.sum(),v@(p**2)/(3*h*h)])
        odd=v@(p*j1)/h
        cross=np.array([[v@j0,-odd],[odd,v@(p**2*(j0-2*j1/z))/h**2]])
        return np.block([[local,cross],[cross.T,local]])
    np.testing.assert_allclose(matrix(0),np.eye(4),atol=2e-8)
    X,Y=matrix(-1)/2,matrix(1)/2
    G,eps=clock(X,Y)
    local,_=clock(X[:2,:2],Y[:2,:2])
    freq=np.sqrt(-np.diag(local@local)[:2])
    rms=np.sqrt(np.diag(matrix(2))[:2])
    conversion=rms/freq
    return X,Y,G,local,h,conversion


def measure(width,d,cut,step):
    X,Y,G,local,h,conversion=probes(width,d,cut,step)
    # Difference between a +1 left excitation and no left excitation.
    # A translated unit right bump projects onto mode 3 with slope h.
    assert G[3,0]==0
    a=(G@G)[3,0]/h
    dt=.0005
    fd=(expm(dt*G)+expm(-dt*G))[3,0]/(dt**2*h)
    np.testing.assert_allclose(fd,a,rtol=3e-5,atol=1e-12)
    return [h,*conversion,a,a*conversion[0]**2,a*conversion[1]**2]


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[]
    for width in (.5,.75):
        for d in (2,4,8,16):
            for cut,step in [(64,.02),(96,.01),(128,.005)]:
                h,b0,b1,a,p0,p1=measure(width,d,cut,step)
                for sign in (-1,1):
                    rows.append([width,d,cut,step,sign,h,b0,b1,sign*a,sign*p0,sign*p1,d*d*p0])
            print(width,d,b0,b1,a,p0,d*d*p0)
    with (OUT/'wave.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('radius d cutoff dk sign shift_gain clock_even clock_odd modular_accel even_accel odd_accel signed_d2_even'.split())
        writer.writerows(rows)


if __name__=='__main__':
    run()
