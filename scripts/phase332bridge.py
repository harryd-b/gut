"""Axisymmetric, time-symmetric initial data with an asymptotically flat exterior."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import brentq
from phase331 import cap, f, save

out = Path(__file__).resolve().parents[1]/'data'/'phase332'
out.mkdir(parents=True,exist_ok=True)
pi = np.pi


def edges(n,core,R):
    x = list(np.arange(core*n+1)/n)
    h = 1/n
    while x[-1]+1.5*h<R:
        x.append(x[-1]+h)
        h *= 1.12
    return np.r_[x,float(R)]


class Cylinder:
    def __init__(self,n,R):
        a,b = edges(n,2,R),edges(n,6,R)
        b = np.r_[-b[:0:-1],b]
        self.a,self.b = a,b
        r,z = (a[1:]+a[:-1])/2,(b[1:]+b[:-1])/2
        dr,dz = np.diff(a),np.diff(b)
        self.r,self.z = r[:,None],z[None,:]
        self.vol = 2*pi*self.r*dr[:,None]*dz[None,:]
        graph = np.arange(self.vol.size).reshape(self.vol.shape)
        def links(i,j,w):
            i,j,w = i.ravel(),j.ravel(),w.ravel()
            return sp.coo_matrix((np.r_[w,w,-w,-w],(np.r_[i,j,i,j],np.r_[i,j,j,i])),
                                 shape=(graph.size,graph.size))
        M = links(graph[1:],graph[:-1],2*pi*(a[1:-1]/np.diff(r))[:,None]*dz)
        M += links(graph[:,1:],graph[:,:-1],2*pi*(r*dr)[:,None]/np.diff(z))
        # Dirichlet boundary values c/distance for the decaying part.
        edge = np.zeros_like(self.vol)
        H = np.zeros_like(edge)
        wr = 4*pi*R*dz/dr[-1]
        edge[-1,:] += wr
        H[-1,:] += wr/np.hypot(R,z)
        for j in (0,-1):
            wz = 4*pi*r*dr/dz[j]
            edge[:,j] += wz
            H[:,j] += wz/np.hypot(R,r)
        self.lu = splu((M+sp.diags(edge.ravel())).tocsc())
        self.H = H

    def integral(self,x):
        return np.sum(x*self.vol)

    def poisson(self,src,tail=0.):
        # -Laplacian u = src. Include estimated missing integrated source in monopole.
        c = (self.integral(src)+tail)/(4*pi)
        rhs = src*self.vol+c*self.H
        return self.lu.solve(rhs.ravel()).reshape(rhs.shape)

    def matter(self,D,q):
        r,z = self.r,self.z
        t = brentq(lambda x:cap(x)-q,0,pi)
        left = np.clip(z+D/2+1,0,1)
        right = np.clip(z-D/2,0,1)
        theta = (t*(1-np.cos(pi*left))+(pi-t)*(1-np.cos(pi*right)))/2
        dt = pi/2*(t*np.sin(pi*left)+(pi-t)*np.sin(pi*right))
        x = np.minimum(r,1)
        a = pi*(1-1.5*x+.5*x**3)
        da = 1.5*pi*(x*x-1)
        grad = f*f/2*(np.sin(theta)**2*(da**2+(np.sin(a)/r)**2)
                       +2*(1-np.cos(a))*dt**2)
        # Exact integrals over each annulus and axial interval.
        t1 = np.minimum(self.a,1)
        ar = pi*(1-1.5*t1+.5*t1**3)
        radial = -np.diff((1-np.cos(ar))**2)/4
        lz = np.clip(self.b+D/2+1,0,1)
        rz = np.clip(self.b-D/2,0,1)
        az = (t*(1-np.cos(pi*lz))+(pi-t)*(1-np.cos(pi*rz)))/2
        rho = radial[:,None]*np.diff(cap(az))/self.vol
        Q = self.integral(rho)
        part = self.integral(rho*(z<0))
        assert abs(Q-1)<1.e-10 and abs(part-q)<1.e-10
        phi = self.poisson(rho)
        er,ez = np.gradient(-phi,self.r[:,0],self.z[0],edge_order=2)
        B = (er**2+ez**2)/2
        # The source-potential identity accounts for exterior electric energy.
        electric = self.integral(phi*rho)/2
        return grad,B,electric,Q,part

    def solve(self,D,q,k,g=1.):
        # kappa=4 pi G f^2, so G=4 pi kappa for f=1/(4 pi).
        G = 4*pi*k
        grad,B,electric,Q,part = self.matter(D,q)
        B *= g*g
        electric *= g*g
        tail = electric-self.integral(B)
        psi = np.ones_like(B)
        u = psi.copy()
        fac = 2*pi*G
        for iteration in range(150):
            new = 1+self.poisson(fac*(grad*psi+B/psi**3),fac*tail)
            updated = 1+self.poisson(fac*(grad-3*B/psi**4)*u,-3*fac*tail)
            err = max(abs(psi-new).max(),abs(u-updated).max())
            psi,u = new,updated
            if err<2e-10: break
        assert err<2e-10 and psi.min()>.99 and u.min()>0
        lapse = u/psi
        ADM = self.integral(grad*psi+B/psi**3)+tail
        proper = self.integral(grad*psi**2+B/psi**2)+tail
        axis = abs(self.z[0])<D/2
        length = (psi[0,axis]**2)@np.diff(self.b)[axis]
        assert length>=D-1e-10 and (k or abs(length-D)<1e-10)
        return [D,q,k,g,Q,part,self.integral(grad),electric,tail,ADM,proper,
                length,psi.max(),lapse.min(),iteration,err]


def run():
    rows = []
    tests = []
    for n,R in [(12,32),(24,32),(24,64),(36,64)]:
        domain = Cylinder(n,R)
        # Smooth radial reference with known -Laplacian and total source 4 pi.
        exact = (1+domain.r**2+domain.z**2)**(-.5)
        src = 3*exact**5
        phi = domain.poisson(src,4*pi-domain.integral(src))
        tests.append([n,R,np.max(abs(phi-exact)),np.max(abs(phi-exact)[exact>.5])])
        assert tests[-1][2]<.005
        for D in (0,1,2,4,8):
            for k in (0.,.025,.05):
                row = domain.solve(D,1/3,k)
                rows.append([n,R,*row])
                if k==.05:
                    print(n,R,D,np.round(np.array(row)[[4,6,7,8,9,10,11,13]],6),flush=True)
        for q in (.25,.5):
            rows.append([n,R,*domain.solve(4,q,.05)])
        for g in (.5,1.5):
            rows.append([n,R,*domain.solve(4,1/3,.05,g)])
        del domain
    save(out,'reference','resolution boundary max_error inner_error',tests)
    save(out,'gravity','resolution boundary D q kappa g flux left gradient electric correction ADM proper_energy length peak_psi min_lapse iterations residual',rows)


if __name__=='__main__':
    run()
