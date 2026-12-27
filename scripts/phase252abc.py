"""Consistency under interval and ball modular flows, and connected terms."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import roots_legendre, beta, eval_legendre
from numpy.polynomial import Polynomial as Poly

out=Path(__file__).resolve().parents[1]/'data'/'phase252'
out.mkdir(parents=True,exist_ok=True)
pi=np.pi
b=.5
B=Poly([1,0,-1/b**2])**6/(b*beta(.5,7))
Bp,Bpp=B.deriv(),B.deriv(2)


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(header.split())
        wr.writerows(rows)


def moments():
    R=4.
    a=pi/R
    mu,w=roots_legendre(40)
    t,v=roots_legendre(40)
    y=t*b
    def dip(m): return 1.5*(w*mu)@m
    for z in (0.,.6,1.2,-1.2):
        s=y+z*mu[:,None]
        for u in (.00001,.02,.1):
            def shifted(U):
                h=np.tanh(pi*U)
                # Jacobian of the inverse interval transformation.
                return dip(((1-h*h)/(1-h*s/R)**2)@(v*b*B(y)))
            slope=(shifted(u)-shifted(-u))/(2*u)
            if u<.001: np.testing.assert_allclose(slope,2*a*z,atol=1e-8)
            yield z,u,shifted(u),slope,2*a*z


def correction():
    # For degree l choose h equal to l derivatives of a compact bump.
    # This is the plane transform of a solid harmonic differential operator.
    x,w=roots_legendre(48)
    for l in range(1,7):
        P=Poly([1,0,-1])**(l+4)
        h=P.deriv(l)(x)
        ih=P.deriv(l-1)(x)
        m=(w*x**l)@h
        naive=(4-x*x)*P.deriv(l+1)(x)
        raw=(w*x**(l-1))@naive
        extra=(w*x**(l-1))@ih
        corrected=naive+l*(l+1)*ih
        residual=max(abs((w*x**j)@corrected/m) for j in range(l))
        np.testing.assert_allclose(-raw/extra,l*(l+1),atol=1e-8)
        assert residual<1e-8
        yield l,raw/m,-raw/extra,l*(l+1),residual


def direct():
    # Compare angular correction to direct plane integrals of ball evolution.
    R=4.
    a=pi/R
    x,w=roots_legendre(24)
    for z in (0.,.6,1.2,-1.2):
        for mu in (-.9,-.3,.2,.8):
            y=b*np.linspace(-.93,.93,31)
            s=y+z*mu
            r2=(b*b-y[:,None]**2)*(1+x)/2
            u=1-(y[:,None]**2+r2)/b**2
            norm=2*pi*b**3*beta(1.5,6)
            f=u**5/norm
            fy=-10*y[:,None]*u**4/(b*b*norm)
            lap=(-30*u**4+80*(1-u)*u**3)/(b*b*norm)
            V=a*(R**2-s[:,None]**2-r2-z*z*(1-mu**2))
            def plane(A):return pi*(b*b-y*y)/2*(A@w)
            # Differentiate at fixed transverse radius. Boundary values vanish.
            df=plane(V*fy-2*a*s[:,None]*f)
            dg=plane(V*lap-2*a*(-10*(r2+s[:,None]*y[:,None])*u**4/(b*b*norm)+f))
            v=a*(R**2-s*s)
            expected_f=v*Bp(y)-a*((1-mu**2)*z*z*Bp(y)+2*z*mu*B(y))
            expected_g=v*Bpp(y)-a*((1-mu**2)*z*z*Bpp(y)+2*z*mu*Bp(y))
            errors=[max(abs(df-expected_f)),max(abs(dg-expected_g))]
            assert max(errors)<1e-9,errors
            yield z,mu,*errors


def interaction():
    for N in (16,32):
        x,w=roots_legendre(N)
        for R in (12.,24.):
            for d in (2.,4.,8.,16.):
                for center in (0.,1.,2.):
                    left,right=center-d/2,center+d/2
                    assert right+b<R
                    interval=correction=0.
                    for sign in (-1,1):
                        delta=sign*b*(1+x[:,None])
                        mu=delta/d
                        half=b-abs(delta)/2
                        y=half*x
                        s=y+center*mu
                        integrand=(b*w[:,None]/(2*d))*half*w*Bp(y+delta/2)*Bp(y-delta/2)/(2*R)
                        interval+=np.sum(integrand*(R*R-s*s))
                        correction-=np.sum(integrand*left*right*(1-mu*mu))
                    exact=-left*right/(2*R*d**3)
                    np.testing.assert_allclose([interval,correction],[-exact,exact],rtol=0,atol=2e-11)
                    for A,Bamp in ((1,1),(1,-1),(2,2)):
                        factor=A*Bamp
                        yield N,R,d,center,A,Bamp,factor*interval,factor*correction,factor*(interval+correction),factor*exact


if __name__=='__main__':
    save('interval','offset u dipole derivative limit',moments())
    save('harmonics','ell naive coefficient expected residual',correction())
    save('ball','offset cosine f_error g_error',direct())
    save('pair','order R d center A B interval correction total expected_correction',interaction())
