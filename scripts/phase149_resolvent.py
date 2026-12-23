"""Post-freeze check at spectral parameter i with independent gap refinement."""
from pathlib import Path
import numpy as np
from phase149_response import grid, bump, pi
import csv,sys


def check(r,c,width):
    a,b,d,e=np.exp([-.35-r,-.35+r,.35-r,.35+r])
    B,P=d-a,e-b
    z=1-(b-a)*(e-d)/(B*P)
    u,q=grid(256,[c-width,c+width])
    x=np.exp(u)
    R=abs((x-b)*(x-e)/((x-a)*(x-d)))
    wt=q*x*bump(u-c,width)[0]
    A=wt/((x-a)*(x-d))
    C=wt/((x-b)*(x-e))
    # Stone integral weighted by 1/(lambda-i); the real part vanishes by parity.
    w,t=grid(128,np.arange(0,25,2))
    theta=np.arccos(1-2*z)
    y,h=grid(128,[0,1])
    phi=theta*(1-y*y)
    den=np.sqrt(np.sin(theta*(1-y*y/2))*np.sin(theta*y*y/2))
    F=np.cos(np.outer(.5+1j*w,phi))@(2*theta*y*h/(pi*den))
    mat=np.exp(1j*np.outer(w,np.log(R*B/P)))
    density=-(B*(mat@A)/F+P*(mat@C)/F.conj())/pi
    lam=np.tanh(pi*w)
    spectral=t@np.imag(density/(lam-1j))
    # Upper resolvent delta=-1/4. Compute J directly with t=y^4/(y^4+(1-y)^4).
    previous=None
    for n in (64,128,256):
        y,h=grid(n,[0,1])
        den=y**4+(1-y)**4
        gap=-(P/B)**(-.25)/B*(h@(4*y*y/den*(1-z*y**4/den)**(-.25)))
        direct=np.cos(pi/4)*(A@R**(-.25))/gap
        err=abs(spectral-direct)
        step=abs(direct-previous) if previous is not None else ''
        yield r,n,direct,spectral,err,step
        previous=direct
    assert max(err,step)<1e-8


if __name__=='__main__':
    with (Path(sys.argv[1])/'resolvent.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('radius gap_order direct spectral gap change'.split())
        for case in [(.10,-.35,.05),(.125,-.32,.045)]:
            writer.writerows(check(*case))
