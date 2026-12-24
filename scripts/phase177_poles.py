"""Complex outgoing Wronskians in the three polar channels."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import root
from phase168_pole import solve
from phase176_poles import rectangle
from phase177 import profile,base,grid,generator,regular,outgoing,march,wr


def ray(sol,R,h,angle,length):
    d = np.exp(1j*angle)
    def rhs(t,y):
        z = R+d*t
        f,v = y
        return d/z*np.array([v,np.sin(2*f)+base.charge(f)*base.qp(f)/z**2-v])
    field = solve(rhs,(0,length),sol.sol(np.log(R)),1e-11,True)
    t = grid(np.linspace(length,0,round(length/h)+1))
    return R+d*t,field(t)


def prepare(sol,R,h,start,angle,length,control=''):
    x,fv = ray(sol,R,h,angle,length)
    a = generator(x,fv,control=control)
    def det(k):
        k = np.atleast_1d(k).astype(complex)
        assert (k*(x[0]-R)).imag.min()>0
        u = regular(sol,k,R,h,start,control)
        g = march(x,a,k,outgoing(k,x[0],control))
        return np.linalg.det(wr(g,u))*(-k**6/4725)
    return det


def count(det,k):
    y = det(k)
    d = np.angle(np.roll(y,-1)/y)
    return [round(sum(d)/(2*np.pi)),min(abs(y)),max(abs(d))]


def pole(det):
    def fun(p):
        y = det(complex(*p))[0]
        return [y.real,y.imag]
    ans = root(fun,[3.18,-.39],tol=1e-9)
    k = complex(*ans.x)
    err = abs(det(k)[0])
    slope = abs((det(k+1e-5)-det(k-1e-5))[0])/2e-5
    return [k.real,-k.imag,err,slope]


def run(out):
    sol = profile()
    rows = []
    for args,n in [((2.,.02,.012,1.06,40),64),((2.5,.01,.006,1.16,48),128)]:
        det = prepare(sol,*args)
        k = rectangle(.15,4,.15,n)
        narrow = count(det,k)
        deep = count(det,rectangle(2.5,3.8,.9,n))
        free = max(abs(prepare(sol,*args,'free')(k[::8])-1))
        radial = count(prepare(sol,*args,'radial'),rectangle(.85,2.4,.95,n))
        print(args,narrow,deep,free,radial,flush=True)
        result = pole(det)
        print('pole',result,flush=True)
        rows.append([*args,n,*narrow,*deep,free,*radial,*result])
    base.save(out,'poles','R h start angle length n narrow min1 step1 deep min2 step2 free radial min3 step3 omega gamma error slope',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
