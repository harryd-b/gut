"""Phase 235. Static energy of radial trial data, in units f_site=1."""
import numpy as np
from numpy import pi,sin,cos
from scipy.special import roots_legendre,eval_legendre
from scipy.linalg import solve_banded,solveh_banded
from scipy.optimize import minimize

V=np.array([list(map(int,format(i,'04b'))) for i in range(16) if i not in (0,9,6,15)])
A=(V@V[:,[1,0,3,2]].T)%2
L=np.diag(A.sum(0))-A
N=len(V)
np.testing.assert_allclose(np.linalg.eigvalsh(L),[0,4,4,4,6,6]+[8]*6,atol=1e-10)


def degree(f):
    return (f-sin(f)*cos(f))/pi


class Core:
    def __init__(self,n=320,R=2.,ell=4,Z=1.,M=1.,neutral=False):
        self.nodes=np.r_[0,np.geomspace(1e-5,R,n)]
        self.dr=dr=np.diff(self.nodes)
        self.r=r=(self.nodes[1:]+self.nodes[:-1])/2
        self.vol=4*pi*r*r*dr
        self.Z,self.M,self.neutral=Z,M,neutral
        ls=np.arange(0,ell+1,2)
        m=self.m=len(ls)
        u,w=roots_legendre(ell+3)
        basis=np.array([np.sqrt(2*j+1)*eval_legendre(j,u) for j in ls])
        self.S=(basis*(w/2*(1-u*u)))@basis.T
        edge=-4*pi*Z/np.diff(1/r)
        angular=dr.copy()
        angular[-1]/=2
        diag=(np.r_[0,edge]+np.r_[edge,0])[:,None]+4*pi*Z*angular[:,None]*ls*(ls+1)
        diag[-1]+=4*pi*Z*r[-1]*(ls+1)
        self.base=np.zeros((m+1,n*m))
        self.base[0]=diag.ravel()
        self.base[m,:-m]=-np.repeat(edge,m)
        k=self.vol/dr**2
        d0=2*pi*dr*(2+6*M*M*r*r)
        d=k[:-1]+k[1:]+d0[:-1]+d0[1:]
        root=np.empty_like(d)
        root[0]=np.sqrt(d[0])
        for i in range(1,len(d)):
            root[i]=np.sqrt(d[i]-(k[i]/root[i-1])**2)
        off=-k[1:-1]/root[:-1]
        self.lo=np.array([root,np.r_[off,0]])
        self.hi=np.array([np.r_[0,off],root])

    def gauss(self,q,h,flux):
        m=self.m
        mat=self.base.copy()
        for j in range(m):
            for i in range(j+1):
                mat[j-i,i::m]+=h*self.S[j,i]
        rhs=np.zeros((len(q),m,2))
        rhs[:,0,0]=q
        rhs[:,:,1]=h[:,None]*self.S[0]
        sol=solveh_banded(mat,rhs.reshape(-1,2),lower=True).reshape(rhs.shape)
        a,b=sol[:,:,0],sol[:,:,1]
        cap=h@(self.S[0,0]-b@self.S[0])
        if self.neutral:
            assert flux==1.
            mu=0.
        else:
            mu=(h@(a@self.S[0])+flux-1)/cap
        phi=a+mu*b
        diff=phi.copy()
        diff[:,0]-=mu
        assert abs(4*pi*self.Z*self.r[-1]*phi[-1,0]-flux)<1e-7
        return phi[:,0],np.sum((diff@self.S)*diff,axis=1),mu,cap

    def energy(self,F,gap,flux=1.):
        r=self.r[:,None]
        vol=self.vol[:,None]
        mid=(F[:-1]+F[1:])/2
        jumps=np.diff(F,axis=0)
        S,C=sin(mid),cos(mid)
        q=-np.diff(degree(F),axis=0).sum(axis=1)
        h=self.vol*(S*S).sum(axis=1)
        phi,sq,mu,cap=self.gauss(q,0*h if self.neutral else h,flux)
        LS,LC=S@L,C@L
        grad=np.sum(vol*(.5*(jumps/self.dr[:,None])**2+(S/r)**2))
        graph=self.M**2/2*np.sum(vol*(LS*S+LC*C))
        electric=.5*(q@phi+mu*(flux-1))
        mass=gap**2*h.sum()/3
        g=vol*(2*S*C/r**2+self.M**2*(C*LS-S*LC)+
               S*C*(2*gap**2/3-(0 if self.neutral else sq[:,None])))
        deriv=-np.diff(vol*jumps/self.dr[:,None]**2,axis=0)+.5*(g[:-1]+g[1:])
        deriv+=np.diff(phi)[:,None]*2*sin(F[1:-1])**2/pi
        return grad+graph+electric+mass,deriv,(mu,cap,grad,graph,electric,mass)

    def relax(self,gap,flux=1.,seed=None):
        F=np.zeros((len(self.nodes),N))
        F[:,0]=pi*np.exp(-self.nodes*np.sqrt(self.Z)/.05)
        F[-1]=0
        if seed is not None:
            F=seed.copy()
        def unpack(x):
            G=F.copy()
            G[1:-1]+=solve_banded((0,1),self.hi,x.reshape(-1,N))
            return G
        def fun(x):
            E,g,_=self.energy(unpack(x),gap,flux)
            return E,solve_banded((1,0),self.lo,g).ravel()
        opt=minimize(fun,np.zeros(F[1:-1].size),jac=True,method='L-BFGS-B',
                     options=dict(ftol=1e-15,gtol=1e-9,maxiter=1500))
        assert max(abs(opt.jac))<3e-6,(opt.message,max(abs(opt.jac)))
        G=unpack(opt.x)
        E,_,info=self.energy(G,gap,flux)
        radius=np.interp(.5,1-degree(G).sum(axis=1),self.nodes)
        return G,np.array([E,radius,*info])

