"""Axial dipole. Eliminate the shift, then match all three canonical fields."""
from phase291seed import np,background,fields,k,target,rad,csv,folder
from scipy.integrate import cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar,root
from scipy.linalg import solve_banded
from concurrent.futures import ProcessPoolExecutor
import sys
out=folder.parent/'phase295'
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

class Dipole:
    def __init__(self,p=target,g=k,h=.04,R=60,cut=.52,isolated=False,scale=1.):
        self.meta=dict(s=p/100,kappa=g,h=h,R=R,cut=cut,isolated=int(isolated),scale=scale)
        sol=background(p,g)
        r=np.linspace(.0001,R,40001)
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
        self.cut=3*(np.searchsorted(r[::2],cut)-1)
        self.shift=b[-1]*(1+u[-1]/np.tan(F[-1]))/R/scale
        self.U=A[-1]*b[-1]*np.array([0,2/R**2,1+2/R**2])/scale**2
        # Midpoint quadrature of positive derivative and potential squares.
        m=slice(1,None,2)
        q=rad.charge(F)
        dq=-2*np.sin(F)**2*u/(np.pi*r)
        c=np.array([np.sqrt(s),np.sqrt(1-s)])
        if isolated:c[1]=0
        P=np.column_stack([f,q*c[0],(q+h0)*c[1]])[m]
        U=(4*g*A*b/r**4)[m,None,None]*P[:,:,None]*P[:,None,:]
        U[:,1,1]+=(2*A*b/r**2)[m]
        U[:,2,2]+=(A*b*(1+2/r**2))[m]
        L=np.tile(-np.eye(3)/dx,(n,1,1));B=-L.copy()
        L[:,0,0]*=f[:-1:2]/f[m];B[:,0,0]*=f[2::2]/f[m]
        L[:,0,1:]=B[:,0,1:]=(b*dq/f)[m,None]*c/2
        gram=lambda a,b:(a.transpose(0,2,1)@b+U*.25)*dx/scale
        diag=gram(B,B);diag[:-1]+=gram(L,L)[1:]
        side=gram(L,B)[1:]
        band=np.zeros((11,3*n))
        for i in range(3):
            for j in range(3):
                band[5+i-j,j::3]=diag[:,i,j]
                band[2+i-j,3+j::3]=side[:,i,j]
                band[8+j-i,i:-3:3]=side[:,i,j]
        self.band=band
        self.mass=np.full(3*n,self.dx);self.mass[-3:]*=.5
        self.rhs=np.zeros((3*n,3),complex)
        self.rhs[self.cut:self.cut+3]=np.eye(3)

    def match(self,w,full=False):
        # Continue a chosen open/closed sheet locally around a real frequency.
        z=1j*np.sqrt(w*w-self.U+0j)
        if w.real<1:z[2]=-np.sqrt(self.U[2]-w*w+0j)
        z[0]+=self.shift
        mat=self.band.astype(complex)
        mat[5]-=self.mass*w*w
        mat[5,-3:]-=z
        G=solve_banded((5,5),mat,self.rhs,overwrite_ab=True,check_finite=False)
        D=np.linalg.inv(G[self.cut:self.cut+3])
        if not full:return D
        T=G[-3:]@D
        return D,T,z.imag

    def measure(self,w,detail=False):
        D,T,weights=self.match(w,True)
        _,sing,vh=np.linalg.svd(D)
        v=vh[-1].conj()
        a=T@v
        flux=weights*abs(a)**2
        defect=np.linalg.norm((D.conj().T-D)/(2j)-T.conj().T@(weights[:,None]*T))
        row=dict(**self.meta,w=w,minimum=sing[-1],flux=sum(flux),winding=flux[0],maxwell=flux[1],massive=flux[2],
                 windingCore=abs(v[0])**2,maxwellCore=abs(v[1])**2,massiveCore=abs(v[2])**2,
                 fluxError=defect,symmetry=np.linalg.norm(D-D.T))
        if detail:
            v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
            for name,val in zip(['X','A','B','outX','outA','outB'],np.r_[v,T@v]):
                row[name+'Real']=val.real;row[name+'Imag']=val.imag
            for i in range(3):
                for j in range(3):
                    row[f'power{i}{j}']=weights[i]*abs(T[i,j])**2
        return row

    def refine(self,lo,hi):
        center=(lo+hi)/2
        result=minimize_scalar(lambda d:np.linalg.svd(self.match(center+d),compute_uv=False)[-1],
                               bounds=(lo-center,hi-center),method='bounded',options={'xatol':1e-14})
        w=center+result.x
        result=minimize_scalar(lambda d:np.linalg.svd(self.match(w+d),compute_uv=False)[-1],
                               bounds=(-1e-7,1e-7),method='bounded',options={'xatol':1e-14})
        w+=result.x
        row=self.measure(w,True)
        def fun(z):
            val=np.linalg.det(self.match(complex(*z)))
            return [val.real,val.imag]
        sol=root(fun,[w,-min(row['minimum']*.02,5e-6)],tol=1e-12)
        pole=complex(*sol.x)
        err=np.linalg.svd(self.match(pole),compute_uv=False)[-1]
        ok=abs(pole.real-w)<.02 and abs(pole.imag)<.05 and err<1e-7 and pole.real<.999
        row.update(pole=pole.real if ok else None,gamma=-pole.imag if ok else None,residual=err if ok else None)
        return row

def scan(args):
    obj=Dipole(*args)
    frequencies=np.r_[np.linspace(.05,.94,179),np.linspace(.941,.99,50)]
    rows=[obj.measure(w) for w in frequencies]
    y=np.array([r['minimum'] for r in rows])
    ix=np.where((y[1:-1]<y[:-2])&(y[1:-1]<y[2:]))[0]+1
    minima=[obj.refine(frequencies[i-1],frequencies[i+1]) for i in ix]
    rows.extend(obj.measure(w) for w in [1.05,1.3,1.6])
    print(args,len(minima),[(round(v['w'],6),round(v['minimum'],7),v['gamma']) for v in minima],flush=True)
    return rows,minima
if __name__=='__main__':
    args=[(p,k) for p in (23.6,23.7023,target,24,25,26)]+[(target,g) for g in (.1898,.1902)]+[(target,k,.04,60,.52,True)]
    if 'test' in sys.argv:
        rows,mins=scan((target,k))
        print(max(v['fluxError'] for v in rows),max(v['symmetry'] for v in rows))
    else:
        with ProcessPoolExecutor(6) as pool:a=list(pool.map(scan,args))
        save('scan',[r for rows,m in a for r in rows])
        save('minima',[r for rows,m in a for r in m])
