"""One-particle spectral calculations. All times are modular parameters."""
import numpy as np
from scipy.special import ellipk,roots_legendre,expit
from scipy.optimize import brentq
from scipy.special import eval_legendre
from phase145_detector import bump,line

pi=np.pi

def grid(n,a,b):
    x,w=roots_legendre(n)
    return (a+b)/2+(b-a)*x/2,(b-a)*w/2

def panels(n,cut,step):
    x,w=grid(n,0,step)
    return (np.arange(0,cut,step)[:,None]+x).ravel(),np.tile(w,int(cut/step))

def mehler(z,w,n):
    # Legendre function F(w) times exp(-theta*w) to avoid overflow
    theta=np.arccos(1-2*z)
    y,q=grid(n,0,1)
    t=theta*(1-y*y)
    h=theta*y*q/(pi*np.sqrt(np.sin(theta*(1-y*y/2))*np.sin(theta*y*y/2)))
    return (np.exp(-np.outer(w,theta+t)+.5j*t)+np.exp(-np.outer(w,theta*y*y)-.5j*t))@h

def pulse(c,r,centre,width,w,n,phase):
    a,b,d,e=np.exp([-c-r,-c+r,c-r,c+r])
    base,q=grid(n,0,width/2)
    u=(centre-width+np.arange(4)[:,None]*width/2+base).ravel()
    q=np.tile(q,4)
    x=np.exp(u)
    y=np.log(abs((x-b)*(x-e)*(d-a)/((x-a)*(x-d)*(e-b))))
    yp=1/(x-b)+1/(x-e)-1/(x-a)-1/(x-d)
    wt=-q*x*yp*bump(u-centre,width)[0]
    h=wt/np.sqrt(1-(np.sinh(r)/np.sinh(c)/np.cosh(y/2))**2)
    vec=np.stack((wt,h*np.tanh(y/2),h),axis=1)
    ft=np.vstack([np.exp(1j*np.outer(t,y))@vec for t in np.array_split(w,1+len(w)//512)])
    odd=phase.real*ft[:,1]-1j*phase.imag*ft[:,2]
    return ft[:,0],odd if centre<0 else -odd

def spec(c,r,n,cut,times,fshift=0.,gshift=.02):
    z=1-(np.sinh(r)/np.sinh(c))**2
    theta=np.arccos(1-2*z)
    w,q=panels(n if cut<=32 else min(n,128),cut,4)
    F=mehler(z,w,n)
    phase=F/abs(F)
    inv=np.exp(-theta*w)/abs(F)
    lam=np.tanh(pi*w)
    rho=2*lam/(pi*w)*inv**2
    norm=2*ellipk(1-z)/ellipk(z)
    moment=2*q@(rho*(2*pi*w)**2)
    f,u=pulse(c,r,-c+fshift,.05,w,n,phase)
    g,v=pulse(c,r,c+gshift,.05,w,n,phase)
    prop=np.exp(2j*pi*np.outer(times,w))
    loss=(4*np.sin(pi*np.outer(times,w))**2)@(q*rho)
    response=np.real((prop-1)@(q*u*inv))/pi
    receiver=np.imag(prop.conj()@(q*w*(f.conj()*g+u.conj()*v)))/(2*pi)
    var=q@(w*(abs(f)**2+abs(u)**2)/(4*pi*lam))
    cov=q@(w*(f.conj()*g+u.conj()*v).real/(4*pi*lam))
    vg=q@(w*(abs(g)**2+abs(v)**2)/(4*pi*lam))
    return norm,2*q@rho,moment,var,loss,response,receiver,cov,vg
