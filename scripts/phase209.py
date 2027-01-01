"""Compare plane projections of neutral pairs with spatial shell quadrature."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline
from scipy.signal import fftconvolve
from phase161 import save
from phase207 import eye, R, rule, jac, core, core_measure


def projection(n):
    # A radial shell projects uniformly onto its diameter.
    r = np.linspace(0, .75, n+1)
    x = np.outer(r,[.36,.48,.8])
    mat = np.concatenate([core(x,eye)[...,None],jac(x,eye,.05/n)],axis=-1)
    integrand = -np.linalg.det(mat)*r/np.pi
    p = -cumulative_trapezoid(integrand[::-1],r[::-1],initial=0)[::-1]
    p = np.r_[p[:0:-1],p]
    ds = r[1]
    p /= ds*p.sum()
    corr = fftconvolve(p,p[::-1],mode='full')*ds
    t = np.arange(-2*n,2*n+1)*ds
    return t,corr,CubicSpline(t,corr)


def planes(C,d,T,axis,n):
    # Polar axis along separation. Integrate only possible overlap.
    u,w = rule(n)
    mu = u*min(1.,1.5*np.linalg.norm(T,2)/d)
    perp = np.cross(axis,[1.,0.,0.])
    perp /= np.linalg.norm(perp)
    directions = mu[:,None]*axis+np.sqrt(1-mu**2)[:,None]*perp
    a = np.linalg.norm(directions @ T,axis=1)
    v = d*mu/a
    mask = v < 1.5
    weights = w[mask]*mu[-1]/u[-1]
    return (weights @ (C(v[mask])/a[mask]),
            -weights @ (C(v[mask],1)*mu[mask]/a[mask]**2))


def spatial(d,b,c,n):
    # Independent double shell integral. The undistorted difference
    # has isotropic direction at fixed length by rotational invariance.
    r,w = rule(n)
    mass = core_measure(eye,n)[1]
    mass /= mass.sum()
    z,v = rule(24)
    mu = 2*z-1
    rr = r[:,None]*r
    avg = np.zeros_like(rr)
    for angle,weight in zip(mu,v):
        length = np.sqrt(r[:,None]**2+r**2-2*rr*angle)
        dist2 = (d+c*length[...,None]*mu)**2+(b*length[...,None])**2*(1-mu**2)
        avg += weight*((1/np.sqrt(dist2)) @ v)
    return mass @ avg @ mass


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    pairs,shapes = [],[]
    for n in (256,512,1024):
        t,corr,C = projection(n)
        z = eye[2]
        for d in (2,4,8,16,32):
            I,grad = planes(C,d,eye,z,96)
            # d times derivative of the orientation-averaged log kernel.
            dm = (t[1]-t[0])*(corr @ (1-t/(2*d)*np.log((d+t)/(d-t))))/np.pi
            assert max(abs(2*d*I-1),abs(2*d*d*grad-1)) < 1.e-5
            for q in (1,2):
                pairs.append([n,d,q,0.,q*q*I,q*q*grad,q*q*dm/d])
        b,c = np.sqrt(2),.5
        T = np.diag([b,b,c])
        for d in (3,6,12):
            ref = spatial(d,b,c,n//8)
            I,grad = planes(C,d,T,z,128)
            rotated,_ = planes(C,d,R @ T @ R.T,R @ z,128)
            assert abs(I-rotated) < 1.e-12
            shapes.append([n,d,2*I,2*rotated,ref,abs(2*I/ref-1),2*grad])
            if n == 1024:
                assert abs(2*I/ref-1) < .001
    save(out,'pair','grid d Q fused_E1 overlap_P dP_dd dM_dd',pairs)
    save(out,'shape','grid d twice_overlap rotated spatial relative_error twice_dP_dd',shapes)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
