"""Dual norm in physical-coordinate quadratic forms on the two windows."""
import numpy as np
from scipy.integrate import cumulative_simpson,simpson
from phase150_core import pi,mehler,expit,grid


def metrics(c,r,y):
    a,b,d,e=np.exp([-c-r,-c+r,c-r,c+r])
    p=expit(y+np.log((e-b)/(d-a)))
    q=expit(-y-np.log((e-b)/(d-a)))
    mid=(q*(b+e)+p*(a+d))/2
    rad=np.sqrt(mid**2-q*b*e-p*a*d)
    for x in (mid-rad,mid+rad):
        dx=p*q*abs((x-a)*(x-d)-(x-b)*(x-e))/(2*rad)
        yield dx,2*dx/(1+x*x)


def dual(c,r,n,cut,times,period=256,diagnostics=None):
    z=1-(np.sinh(r)/np.sinh(c))**2
    theta=np.arccos(1-2*z)
    count=int(period*n)
    y=np.arange(-40*n,40*n+1)/n
    w=np.arange(1,int(cut*period/(2*pi))+1)*2*pi/period
    inv=np.exp(-theta*w)/mehler(z,w,n)
    # First row derivative at zero, other rows divided by signed delay.
    arg=2j*pi*w
    coef=np.array([arg if s==0 else np.expm1(arg*s)/s for s in times])
    def synth(F):
        h=np.zeros((len(times),count//2+1),complex)
        h[:,1:len(w)+1]=coef*F
        return np.fft.irfft(h,n=count)[:,np.arange(-40*n,40*n+1)]*n
    kernel=(np.tanh(y/2)*synth(inv.real)+synth(1j*inv.imag))/np.sqrt(1-(1-z)/np.cosh(y/2)**2)
    A=cumulative_simpson(kernel,dx=1/n,axis=1,initial=0)
    cost=np.zeros((len(times),2,2))
    for j,pair in enumerate(metrics(c,r,y)):
        for i,dx in enumerate(pair):
            mean=simpson(A*dx,dx=1/n,axis=1)/simpson(dx,dx=1/n)
            grad=A-mean[:,None]
            cost[:,i,j]=simpson(grad**2*dx,dx=1/n,axis=1)
            if diagnostics is not None:
                # Derivative basis in t, Dirichlet sine profiles. Report zero-delay coefficient.
                u=cumulative_simpson(dx,dx=1/n,initial=0)
                modes=np.cos(np.outer(np.arange(1,65),pi*u/u[-1]))
                coeff=simpson(modes*(grad[0]*dx),dx=1/n,axis=1)*np.sqrt(2/u[-1])
                partial=np.cumsum(coeff**2)
                assert partial[-1]<=cost[0,i,j]+1e-8
                diagnostics.append([n,i,j,*partial[[0,3,15,63]],cost[0,i,j],
                                    simpson(grad[0]**2*dx*np.exp(.625),dx=1/n,axis=0) if i==0 else ''])
    return cost


def series(z,w):
    m=np.ones_like(w,dtype=complex)
    total=m.copy()
    for j in range(1,6001):
        ratio=z*(j-1-1j*w)*(j+1j*w)/j**2
        m*=ratio
        total+=m
        if j>100 and max(abs(ratio))<1 and max(abs(m/total))/(1-max(abs(ratio)))<2e-14:
            return total
    raise ArithmeticError('no convergence')


def independent(c,r):
    # Alternate density from upper resolvent boundary, hypergeometric series.
    z=1-(np.sinh(r)/np.sinh(c))**2
    w,h=grid(256,0,16)
    rho=2/np.cosh(pi*w)*(series(1-z,w)/series(z,w)).real
    return 2*h@rho,2*h@(rho*(2*pi*w)**2)
