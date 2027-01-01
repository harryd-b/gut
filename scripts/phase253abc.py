"""Phase 253: compact winding, optional flux and dynamical compatibility."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import expit
from phase207 import core,eye,rule
from phase211_planes import measure

pi=np.pi
out=Path(__file__).resolve().parents[1]/'data'/'phase253'
out.mkdir(parents=True,exist_ok=True)


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def profile(r):
    u=np.clip(4*r-2,-1+1e-9,1-1e-9)
    p=expit(-2*u/(1-u*u))
    F=pi*(1-r)*p
    dF=pi*((1-r)*p*(1-p)*(-8*(1+u*u)/(1-u*u)**2)-p)
    return F,dF


def shell(r):
    F,dF=profile(r)
    return -2/pi*np.sin(F)**2*dF


def static():
    for n in (128,256):
        r,w=rule(n)
        x=r[:,None]*eye[2]
        for sign in (-1,1):
            rho,_=measure(x,1e-5,np.zeros(3),np.zeros(3))
            # Spatial reflection reverses the oriented volume.
            U=core(x,sign*eye)
            from phase207 import jac
            D=jac(x,sign*eye,1e-5)
            det=-np.linalg.det(np.concatenate([U[...,None],D],axis=2))/(2*pi*pi)
            assert np.max(abs(det-sign*rho))<1e-9
            degree=w@(4*pi*r*r*det)
            assert abs(degree-sign)<2e-6
            weight=sign*w*shell(r)
            for R in (1.,2.,4.,8.):
                assert np.all(core(R*eye,sign*eye)==[1,0,0,0])
                for mass in (0.,1.):
                    # Direct angular convolution of a spherical shell.
                    u,v=rule(64)
                    dist=np.sqrt((R-r[:,None])**2+4*R*r[:,None]*u)
                    green=np.exp(-mass*dist)/(4*pi*dist)
                    V=weight@(green@v)
                    E=weight@((green*(mass+1/dist)*(R-r[:,None]*(1-2*u))/dist)@v)
                    flux=4*pi*R*R*E
                    amp=weight.sum() if mass==0 else weight@(np.sinh(mass*r)/(mass*r))
                    expected=amp*np.exp(-mass*R)*(1+mass*R)
                    np.testing.assert_allclose(flux,expected,atol=2e-10,rtol=0)
                    if not mass: assert abs(flux-sign)<2e-6
                    yield n,sign,degree,R,mass,V,flux,expected


def mismatch():
    # Inner linear patch of Phase 207. Wave equation for density would
    # imply q_tt=4 pi r^2 rho_r for the charge enclosed in each ball.
    for r in (.05,.1,.15,.2):
        F=pi*(1-r)
        accel=-2*pi/r-np.sin(2*F)/r**2
        actual=-2*np.sin(F)**2/pi*accel
        required=2*pi*np.sin(2*pi*r)-2*(1-np.cos(2*pi*r))/r
        for h in (1e-4,1e-5):
            def q(t):
                y=F+accel*t*t/2
                return 1-(y-np.sin(y)*np.cos(y))/pi
            fd=(q(h)-2*q(0)+q(-h))/h**2
            density=lambda s:shell(s)/(4*pi*s*s)
            wave=4*pi*r*r*(density(r+h)-density(r-h))/(2*h)
            assert abs(fd-actual)<1e-5 and abs(wave-required)<1e-6
            assert actual>0>required
            yield r,h,actual,required,fd,wave,actual-required


def currents():
    x=np.array([[.11,.05,.03],[.26,-.08,.09],[.33,.17,-.15]])
    V=np.array([.13,-.06,.02])
    for name,v,omega in [('translation',V,np.zeros(3)),('rotation',np.zeros(3),eye[2])]:
        for h in (.002,.001,.0005):
            rho,J=measure(x,1e-5,v,omega)
            vel=v+np.cross(omega,x)
            err=np.max(abs(J-rho[:,None]*vel))
            assert err<1e-7
            def density(y):
                r=np.linalg.norm(y,axis=1)
                return shell(r)/(4*pi*r*r)
            dt=(density(x-h*v)-density(x+h*v))/(2*h)
            div=sum((measure(x+h*e,1e-5,v,omega)[1][:,i]-
                     measure(x-h*e,1e-5,v,omega)[1][:,i])/(2*h)
                    for i,e in enumerate(eye))
            if h<.001: assert max(abs(dt+div))<.0005
            yield name,h,max(abs(dt)),np.max(np.linalg.norm(J,axis=1)),err,max(abs(dt+div))


if __name__=='__main__':
    save('static','order sign degree radius mass potential flux analytic_flux',static())
    save('dynamics','r h actual_qtt wave_qtt fd_actual fd_wave mismatch',mismatch())
    save('currents','case step max_rho_dot max_current convective_error continuity_error',currents())
