"""Axisymmetric tangent harmonics and static Maxwell kernels."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.linalg import eigh, eigh_tridiagonal
from phase168 import base, potential

mu,wt = np.polynomial.legendre.leggauss(32)
wt *= .75
sn = np.sqrt(1-mu**2)
def harmonic(j):
    P = Legendre.basis(j)*np.sqrt(2*(2*j+1)/3)
    B = -sn*P.deriv()(mu)/np.sqrt(j*(j+1)) if j else 0*mu
    return P(mu),B


def rotation(j,k):
    a,b = harmonic(j)
    z = -harmonic(k)[1]
    return np.array([wt@(sn*a*z),wt@(mu*b*z)])


def low(j):
    return np.sqrt(np.array([j,j+1])/(2*j+1))


def kernel(x,j):
    u,v = x[:,None],x[None,:]
    G = np.minimum(u,v)*(np.minimum(u,v)/np.maximum(u,v))**j/(2*j+1)
    Dx = G*np.where(u<v,j+1,np.where(u>v,-j,.5))/u
    return G,Dx


class Box:
    def __init__(self,sol,R,h):
        x = h*np.arange(1,round(R/h))
        self.x,self.h = x,h
        F,V = sol.sol(np.log(x))
        self.F,self.S,self.C = F,np.sin(F),np.cos(F)
        self.p,self.rho = base.qp(F),base.qp(F)*V/x
        H = self.S*x
        wall = R*np.sin(sol.sol(np.log(R))[0])
        self.vt = np.diff(np.r_[0.,H,wall],2)/(h*h*H)
        self.vr = potential(sol,x,False)
        self.off = np.full(len(x)-1,-1/h**2)
        self.lap = np.diag(self.off,1)+np.diag(self.off,-1)+np.eye(len(x))*2/h**2
        G,Gx = kernel(x,1)
        self.A,self.Ax = G@(h*self.rho),Gx@(h*self.rho)
        self.I = h*(H@H+self.rho@self.A)
        self.m = h*(x*x)@self.rho

    def axial(self,k):
        x,h,S = self.x,self.h,self.S
        G,_ = kernel(x,k)
        d = self.rho/(x*S)
        M = np.eye(len(x))+h*G*np.outer(d,d)
        K = self.lap+np.diag(self.vt+(k*(k+1)-2)/x**2)
        t,Z = eigh(K,M,driver='gvd')
        if k==1:
            overlap = abs((x*S)@M@Z[:,0])*np.sqrt(h/self.I)
            assert .95 < overlap <= 1+1e-12
            self.orientation = np.sqrt(t[0]),overlap
            t,Z = t[1:],Z[:,1:]
        assert t.min()>0
        return np.sqrt(t),Z/(x[:,None]*np.sqrt(h))

    def polar(self,j,top=False):
        x,h,S,p = self.x,self.h,self.S,self.p
        if not j:
            r,Y = eigh_tridiagonal(2/h**2+self.vr,self.off)
            a = Y/(np.sqrt(h)*x[:,None])
            return np.sqrt(r),a,np.zeros_like(a)
        L = np.sqrt(j*(j+1))
        # Eliminate the Phase 177 electric coordinate z at zero frequency.
        # Keep its leading kinetic norm, including the exterior power-law tail.
        G,D = kernel(x,j)
        e,b = L*p/x**3,self.rho/(x*S)
        V1 = self.vr+L**2/x**2
        V2 = self.vt+(L**2-2)/x**2
        cross = -2*L*self.C/x**2-L*base.charge(self.F)*p/(x**4*S)
        # Mixed derivative of G has a delta piece cancelling b^2.
        K11 = self.lap+np.diag(V1)-h*G*np.outer(e,e)
        K12 = np.diag(cross)-h*D.T*np.outer(e,b)
        K22 = self.lap+np.diag(V2)+h*L**2*G*np.outer(b/x,b/x)
        z1,z2 = -h*G*e,-h*D.T*b
        if top:
            u,v = low(j)
            K = u*u*K11+u*v*(K12+K12.T)+v*v*K22
            z = u*z1+v*z2
        else:
            K = np.block([[K11,K12],[K12.T,K22]])
            z = np.column_stack([z1,z2])
        wall = x[-1]+h
        tail = (x/wall)**j/(2*j+1)
        boundary = np.array([-h*tail*x*e,-h*(j+1)*tail*b])
        edge = low(j)@boundary if top else boundary.ravel()
        M = np.eye(len(K))+z.T@z+(.5+wall/(h*(2*j-1)))*np.outer(edge,edge)
        r,Y = eigh(K,M,driver='gvd')
        assert r.min()>0,(j,r[0])
        a,b = (u*Y,v*Y) if top else np.split(Y,2)
        return np.sqrt(r),a/(np.sqrt(h)*x[:,None]),b/(np.sqrt(h)*x[:,None])
