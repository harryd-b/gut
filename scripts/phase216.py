"""Winding transported through periodic sections by a neutral quaternion pair."""
from pathlib import Path
import sys
import numpy as np
from phase207 import core, eye, rule
from phase207_tail import mul
from phase161 import save

L = 4.


def panel(n,a,b):
    u,w = rule(n)
    pieces = max(1,round(abs(b-a)*2))
    h = (b-a)/pieces
    return (a+h*(np.arange(pieces)[:,None]+u)).ravel(),np.tile(h*w,pieces)


def field(x,y,z,d):
    def ball(X):
        return core(np.stack(np.broadcast_arrays((X+L/2)%L-L/2,y,z),axis=-1),eye)
    return mul(ball(x-d),ball(x)*[1,-1,-1,-1])


def integrate(n,fixed,a,b,transport):
    # Simultaneous rotations about x conjugate U, so determinants are
    # azimuth independent. Integrate the disk in cylindrical coordinates.
    line,w = panel(n,a,b)
    r,v = panel(n,0,.75)
    x,d = (fixed,line[:,None]) if transport else (line[:,None],fixed)
    args = [x,r[None,:],0.,d]
    h = .01/n
    def deriv(i):
        hi,lo = args.copy(),args.copy()
        hi[i] = args[i]+h
        lo[i] = args[i]-h
        return (field(*hi)-field(*lo))/(2*h)
    first = -deriv(3) if transport else deriv(0)
    matrix = np.stack([field(*args),first,deriv(1),deriv(2)],axis=-1)
    density = -np.linalg.det(matrix)/(2*np.pi**2)
    return w @ density @ (2*np.pi*r*v)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    paths = [('once',[0,L],1),('reverse',[0,-L],1),('twice',[0,2*L],1),
             ('return',[0,.63*L,0],1),('conjugate',[0,L],-1)]
    charges,flux = [],[]
    for n in (16,32,64):
        for d in (0.,.25,.6,1.,2.,3.65,4.):
            neg = integrate(n,d,-1.,1.,False)
            pos = integrate(n,d,1.,3.,False)
            charges.append([n,d,neg,pos,neg+pos])
            if n==64:
                assert abs(neg+pos)<.001
                if d==2:
                    assert max(abs(neg+1),abs(pos-1))<.001
        for name,points,sign in paths:
            expected = sign*points[-1]/L
            for cut in (0.,.35,.9,2.,3.85):
                # Quaternion conjugation on the product reverses target
                # volume exactly. Integrate each oriented displacement leg.
                total = sign*sum(integrate(n,cut,a,b,True)
                                 for a,b in zip(points,points[1:]))
                flux.append([n,name,cut,total,expected,abs(total-expected)])
        print(n,max(row[-1] for row in flux if row[0]==n),flush=True)
    save(out,'slices','grid displacement near_origin opposite net',charges)
    save(out,'transport','grid path cut integral expected error',flux)
    assert max(row[-1] for row in flux if row[0]==64)<.001


if __name__=='__main__':
    run(Path(sys.argv[1]))
