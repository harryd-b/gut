"""Odd quadrupole. Real symmetric gyroscopic pencil in optical distance."""
from phase295 import np,background,fields,k,target,rad,csv,folder,cumulative_simpson,CubicSpline,solve_banded,ProcessPoolExecutor
from scipy.sparse import diags,coo_matrix
from scipy.linalg import cholesky_banded
from scipy.sparse.linalg import norm
from phase282gravity import step
from types import SimpleNamespace
from functools import lru_cache

out=folder.parent/'phase296'
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

@lru_cache(None)
def equilibrium(p,g,R):
    sol=background(p,g)
    if R>80:
        # Continue the original nonlinear BVP, using an asymptotic initial guess.
        def guess(y):
            z=sol(np.minimum(y,np.log(80)))
            ratio=np.minimum(1,80/np.exp(y))
            z[:2]*=ratio**2
            z[4]*=ratio
            return z
        sol=step(p/100,g,5e-5,R,2e-8,SimpleNamespace(sol=guess)).sol
    return sol

def band(a,width=7):
    z=a.tocoo()
    assert np.max(abs(z.row-z.col))<=width
    m=np.zeros((2*width+1,a.shape[0]))
    np.add.at(m,(width+z.row-z.col,z.col),z.data)
    return m

class Quad:
    def __init__(self,p=target,g=k,h=.08,R=100,isolated=False,scale=1.,dipole=False):
        self.meta=dict(s=p/100,kappa=g,h=h,R=R,isolated=int(isolated),scale=scale)
        sol=equilibrium(p,g,R)
        r=np.linspace(.0001,R,40001 if dipole else 60001)
        F,u,V,h0,N,A,hy=fields(sol,np.log(r))
        X=cumulative_simpson(1/(A*N),x=r,initial=0)
        n=round(X[-1]/h)
        x=np.linspace(0,X[-1],2*n+1)
        r=CubicSpline(X,r)(x)
        F,u,V,h0,N,A,hy=fields(sol,np.log(r))
        dx=X[-1]/n
        self.dx=dx*scale
        self.n=n
        b=A*N;f=r*np.sin(F);s=p/100
        self.r=r[2::2]
        self.center=A[0]*np.sqrt(N[0])
        self.U=A[-1]*b[-1]*np.array([6/R**2]*3+[1+6/R**2])/scale**2
        # Order G (gravitational), Y (winding), A (Maxwell), B (massive).
        m=slice(1,None,2)
        q=rad.charge(F)
        dq=-2*np.sin(F)**2*u/(np.pi*r)
        c=np.array([np.sqrt(s),np.sqrt(1-s)])
        if isolated:c[1]=0
        lam=0 if dipole else 4
        J=lam*r*r/(4*g)
        M=J+f*f
        ratio=f*f/M
        rootM=np.sqrt(M)
        weight=f*np.sqrt(J/M)
        if dipole:weight=np.ones_like(f)
        dratio=2*ratio*(1-ratio)*b*u/(r*np.tan(F))
        P=np.column_stack([rootM,0*r,q*c[0],(q+h0)*c[1]])[m]
        U=(4*g*A*b/r**4)[m,None,None]*P[:,:,None]*P[:,None,:]
        if not dipole:U[:,1,1]+=(lam*A*b*M/(r*r*J))[m]
        U[:,2,2]+=((lam+2)*A*b/r**2)[m]
        U[:,3,3]+=(A*b*(1+(lam+2)/r**2))[m]
        L=np.tile(-np.eye(4)/dx,(n,1,1));B=-L.copy()
        L[:,0,0]*=rootM[:-1:2]/rootM[m];B[:,0,0]*=rootM[2::2]/rootM[m]
        L[:,1,1]*=weight[m]/weight[:-1:2];B[:,1,1]*=weight[m]/weight[2::2]
        L[:,0,2:]=B[:,0,2:]=(b*dq/rootM)[m,None]*c/2
        gram=lambda a,b:(a.transpose(0,2,1)@b+U*.25)*dx/scale
        diag=gram(B,B);diag[:-1]+=gram(L,L)[1:]
        side=gram(L,B)[1:]
        self.K=np.zeros((15,4*n))
        for i in range(4):
            for j in range(4):
                self.K[7+i-j,j::4]=diag[:,i,j]
                self.K[3+i-j,4+j::4]=side[:,i,j]
                self.K[11+j-i,i:-4:4]=side[:,i,j]
        self.mass=np.full(4*n,self.dx);self.mass[-4:]*=.5
        self.C=np.zeros_like(self.K)
        for j,term in [(0,dratio*rootM/weight),(2,(1-ratio)*b*dq*c[0]/weight),(3,(1-ratio)*b*dq*c[1]/weight)]:
            self.C[8-j,j::4]=self.C[6+j,1::4]=term[2::2]*self.mass[1::4]/scale
        # Approximate outgoing canonical derivatives, including the boundary squares.
        if dipole:return  # stiffness regression only, before outer loads
        self.shift=np.array([b[-1]/R+dratio[-1]/(2*(1-ratio[-1])),
            -b[-1]*(1+u[-1]/np.tan(F[-1]))/R+dratio[-1]/(2*(1-ratio[-1])),0,0])/scale
        self.K[7,-4:]-=self.shift

    def load(self,w):
        z=1j*np.sqrt(w*w-self.U+0j)
        if w.real*self.meta['scale']<1:z[-1]=-np.sqrt(self.U[-1]-w*w+0j)
        return z

    def system(self,w):
        mat=(self.K+w*self.C).astype(complex)
        mat[7]-=w*w*self.mass
        mat[7,-4:]-=self.load(w)
        return mat

    def match(self,w,cut=.52):
        i=4*np.searchsorted(self.r,cut)
        rhs=np.zeros((4*self.n,4),complex);rhs[i:i+4]=np.eye(4)
        g=solve_banded((7,7),self.system(w),rhs,check_finite=False)
        D=np.linalg.inv(g[i:i+4])
        T=g[-4:]@D
        return D,T

    def measure(self,w,cut=.52):
        D,T=self.match(w,cut)
        weights=self.load(w).imag
        _,sv,V=np.linalg.svd(D)
        v=V[-1].conj()
        v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
        a=T@v
        flux=weights*abs(a)**2
        err=np.linalg.norm((D.conj().T-D)/(2j)-T.conj().T@(weights[:,None]*T))
        row=dict(**self.meta,cut=cut,w=w,minimum=sv[-1],flux=sum(flux),error=err)
        for j,name in enumerate('GYAB'):
            row[name+'Real']=a[j].real;row[name+'Imag']=a[j].imag;row[name+'Flux']=flux[j]
        return row

    def linear(self):
        # Mass-normalised real pencil. Factor the winding block as L L^T.
        m=self.mass
        off=np.arange(-7,8)
        K=diags([self.K[7-j,max(j,0):len(m)+min(j,0)] for j in off],off,format='csr')
        W=diags(1/np.sqrt(m))
        K=W@K@W
        D=K[1::4,1::4]
        L=cholesky_banded(np.array([D.diagonal(),np.r_[D.diagonal(-1),0]]),lower=True)
        s=np.arange(1,len(m),4)
        i=np.r_[s,s[1:]];j=np.r_[s,s[:-1]]
        v=np.r_[L[0],L[1,:-1]]
        # Replace Y with (L y+C Z)/w.
        for t in (0,2,3):
            i=np.r_[i,s];j=np.r_[j,s+t-1]
            v=np.r_[v,self.C[8-t,t::4]/m[s]]
        F=coo_matrix((v,(i,j)),shape=K.shape).tocsr()
        self.F=F
        keep=np.ones(len(m));keep[s]=0
        H=diags(keep)@K@diags(keep)+F.T@F
        return band(H,9)
