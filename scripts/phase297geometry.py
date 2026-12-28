"""A smooth, connected S3 texture. Integrate both halves of a prescribed split."""
import numpy as np,csv
from scipy.special import roots_legendre
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'data'/'phase297'
out.mkdir(exist_ok=True)
def write(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def core(x):
    y=x*np.sqrt(1+(x*x).sum(-1,keepdims=True))
    t=(y*y).sum(-1,keepdims=True)
    return np.concatenate([(t-1)/(1+t),2*y/(1+t)],axis=-1)

def field(x,d):
    delta=np.array([0,0,d/2])
    a=core(x+delta);b=core(x-delta)
    v=a[...,1:]
    # Conjugate the second quaternion and rotate its internal frame by pi/2.
    w=b[...,[2,1,3]]*np.array([1,-1,-1])
    return np.concatenate([a[...,:1]*b[...,:1]-(v*w).sum(-1,keepdims=True),
                    a[...,:1]*w+b[...,:1]*v+np.cross(v,w)],axis=-1)

def density(x,d,h):
    u=field(x,d)
    assert np.max(abs((u*u).sum(-1)-1))<1e-12
    j=np.stack([(field(x+h*z,d)-field(x-h*z,d))/(2*h) for z in np.eye(3)],axis=-1)
    return -np.linalg.det(np.concatenate([u[...,None],j],axis=-1))/(2*np.pi**2),.5*(j*j).sum((-1,-2))

def quadrature(d,n):
    t,w=roots_legendre(n)
    t=(t+1)/2;w=w/2
    r=t/(1-t)
    wr=w/(1-t)**2
    # Positive half, integration centred on its core.
    a=d/2;u=a/(1+a)
    z=np.r_[a+r,a-t*u/(1-t*u)]
    wz=np.r_[wr,w*u/(1-t*u)**2]
    vol=2*np.pi*(r*wr)[:,None]*wz
    vals=[]
    for sign in (-1,1):
        x=np.stack(np.broadcast_arrays(r[:,None],0.,sign*z),axis=-1)
        q,e=density(x,d,.0001*48/n)
        vals.extend([np.sum(vol*q),np.sum(vol*e)])
    left,el,right,er=vals
    q,e=density(np.array([[0.,0.,0.]]),d,1e-5)
    assert abs(left+right)<1e-7
    return dict(d=d,n=n,left=left,right=right,total=left+right,sigmaGradient=el+er,midpointGradient=e[0])
if __name__=='__main__':
    rows=[quadrature(d,n) for d in (0,.5,1,2,4,8,16,32,64) for n in (48,96)]
    write('split',rows)
    print(rows[1::2])
    assert max(abs(a['left']-b['left']) for a,b in zip(rows[::2],rows[1::2]))<1e-5
    assert min(a['left'] for a in rows if a['d']>=4)>.95
    z=np.linspace(-6,6,601)
    data=[]
    for d in (0,1,4,8):
        q,e=density(z[:,None]*np.array([0,0,1]),d,1e-5)
        data.extend(dict(d=d,z=r,winding=u,gradient=v) for r,u,v in zip(z,q,e))
    write('axis',data)
