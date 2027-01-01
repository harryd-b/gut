"""Unit Hopf trial field. Coordinates (x,y,z), orientation dx dy dz."""
import csv
from pathlib import Path
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss

pi = np.pi


def save(out, name, columns, rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def require(ok, values):
    if not ok:
        raise ValueError(values)


def field(X):
    r2 = np.sum(X*X,axis=1)
    x,y,z = X.T
    D = 1+r2
    u = (r2-1-2j*z)/D
    v = 2*(x+1j*y)/D
    du = 2*((1-u[:,None])*X-[0,0,1j])/D[:,None]
    dv = 2*([1,1j,0]-v[:,None]*X)/D[:,None]
    b = 2*u.conj()*v
    n = np.column_stack((b.real,b.imag,abs(u)**2-abs(v)**2))
    db = 2*(du.conj()*v[:,None]+u.conj()[:,None]*dv)
    dz = 2*(u.conj()[:,None]*du-v.conj()[:,None]*dv).real
    dn = np.stack((db.real,db.imag,dz),axis=2)
    A = 2*(u.conj()[:,None]*du+v.conj()[:,None]*dv).imag
    B = np.einsum('ni,nki->nk',n,np.cross(dn[:,[1,2,0]],dn[:,[2,0,1]]))
    curl = dn[:,[1,2,0],[2,0,1]]-dn[:,[2,0,1],[1,2,0]]
    contact = (n*curl).sum(axis=1)
    return n,dn,A,B,contact


def integrate(order):
    t,w = leggauss(order)
    r = np.tan(pi*(1+t)/4)
    jac = pi/4*(1+r*r)*r*r
    # Axial symmetry reduces the azimuth for the rotational invariants.
    dirs = np.column_stack([np.sqrt(1-t*t),np.zeros_like(t),t])
    X = (r[:,None,None]*dirs[None,:,:]).reshape(-1,3)
    weights = (2*pi*np.outer(jac*w,w)).ravel()
    n,dn,A,B,_ = field(X)
    e2 = weights@((dn**2).sum(axis=2)/2)
    e4 = weights@(B**2/2)
    hopf = weights@((A*B).sum(axis=1))/(16*pi*pi)
    # e4_z corresponds to the xy area form.
    pieces = np.array([sum(e2[:2]),e2[2],sum(e4[:2]),e4[2]])
    err = max(abs(hopf-1),abs(sum(e2)/(16*pi*pi)-1),abs(sum(e4)/(16*pi*pi)-1))
    require(err<1e-6 or order<48,err)
    return [order,hopf,sum(e2),sum(e4),*pieces,err],pieces


def flux(order):
    t,w = leggauss(order)
    rows = []
    for R in (.25,1,2,8):
        dirs = np.column_stack([np.sqrt(1-t*t),np.zeros_like(t),t])
        n,dn,A,B,contact = field(R*dirs)
        integral = 2*pi*R*R*(w@np.sum(B*dirs,axis=1))
        worst = 0
        for theta in (pi/7,pi/2,pi,2*pi,4*pi):
            c,s = np.cos(theta),np.sin(theta)
            rot = np.array([[c,-s,0],[s,c,0],[0,0,1]])
            moved = field(R*dirs@rot)[0]@rot.T
            worst = max(worst,np.max(abs(moved-n)))
        require(max(abs(integral),worst)<1e-9,(integral,worst))
        rows.append([order,R,integral,worst])
    return rows


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    stats,checks,shapes = [],[],[]
    for N in (24,48):
        line,(a,b,c,d) = integrate(N)
        stats.append(line)
        checks.extend(flux(N))
        for t in (.5,.9,.99,1.,1.01,1.1,2.):
            e2,e4 = a*t+b/t,c/t+d*t
            size = np.sqrt(e4/e2)
            shapes.append([N,t,e2,e4,size,2*np.sqrt(e2*e4)])
        ratio = (b*c/(a*d))**.25
        print(line,'optimal axial ratio',ratio,'energy',2*(np.sqrt(a*c)+np.sqrt(b*d)))
    save(out,'integrals','order Hopf E2 E4 E2perp E2z E4perp E4z error',stats)
    save(out,'flux','order radius flux axial_error',checks)
    save(out,'shape','order axial_ratio E2 E4 optimal_scale energy',shapes)
    z = np.array([-2.,-1.,-.5,0,.5,1.,2.])
    twist = field(np.column_stack((0*z,0*z,z)))[-1]
    require(np.max(abs(twist-16*z/(1+z*z)**2))<1e-12,twist)
    save(out,'contact','z n_dot_curl_n',zip(z,twist))
    loops = []
    for H in range(-3,4):
        for space,target in ((1,0),(2,0),(0,1),(1,1),(2,2)):
            parity = H*(H*space-target)%2
            require(parity==(abs(H)%2)*((space+target)%2),H)
            loops.append([H,space,target,parity,(-1)**parity])
    save(out,'loops','H space_turns target_turns class FR_odd_sign',loops)


if __name__=='__main__':
    main(Path(sys.argv[1]))
