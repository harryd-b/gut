"""Supplementary rotational inertia checks on Hopf trial profiles."""
import importlib
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss

hopf = importlib.import_module("phase158")


def scan(power, R, N):
    t,w = leggauss(N)
    ymax = np.arctan(R)
    r = np.tan(ymax*(1+t)/2)
    jac = ymax*(1+r*r)*r*r/2
    dirs = np.column_stack((np.sqrt(1-t*t),np.zeros_like(t),t))
    X = (r[:,None,None]*dirs[None,:,:]).reshape(-1,3)
    weights = (2*np.pi*np.outer(jac*w,w)).ravel()
    radius = np.repeat(r,N)
    unit = X/radius[:,None]
    Y = X*radius[:,None]**(power-1)
    n,dy,A,B,_ = hopf.field(Y)
    J = radius[:,None,None]**(power-1)*(np.eye(3)+(power-1)*unit[:,:,None]*unit[:,None,:])
    dn = J@dy
    AX = np.einsum('nij,nj->ni',J,A)
    BX = np.einsum('ni,nki->nk',n,np.cross(dn[:,[1,2,0]],dn[:,[2,0,1]]))
    H = weights@((AX*BX).sum(axis=1))/(16*np.pi**2)
    # Spatial rotation only. For a physical vector the target velocity cancels it.
    v = np.cross([0,0,1],X)
    dot = -np.einsum('ni,nij->nj',v,dn)
    cancel = np.max(abs(dot+np.cross([0,0,1],n)))
    mixed = np.einsum('ni,nki->nk',n,np.cross(dot[:,None,:],dn))
    I2 = weights@((dot**2).sum(axis=1))
    I4 = weights@((mixed**2).sum(axis=1))
    return H,I2,I4,cancel


if __name__=='__main__':
    out = Path(sys.argv[1])
    rows = []
    for power in (1,3):
        for R in (4,16,64,256,np.inf):
            if power==1 and np.isinf(R):
                continue
            lo,hi = [scan(power,R,N) for N in (192,256)]
            err = max(abs(a-b)/max(1,abs(b)) for a,b in zip(lo[:3],hi[:3]))
            hopf.require(err<1e-8 and hi[3]<1e-9,(power,R,lo,hi))
            rows.append([power,R,*hi,err])
    hopf.save(out,'tail','radial_power cutoff H_partial I2 I4 cancellation grid_error',rows)
