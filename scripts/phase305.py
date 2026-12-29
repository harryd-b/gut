"""Comoving field equations. No Lorentz factors in the loop solver."""
from pathlib import Path
import numpy as np,csv,sys
from scipy.integrate import solve_bvp,simpson
from scipy.sparse import diags,bmat,eye
from scipy.sparse.linalg import eigs
out=Path(__file__).resolve().parents[1]/'data'/'phase305'
out.mkdir(exist_ok=True)
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

mu=.6
def solve(v,g,old=None):
    def ode(x,y):
        f,r,l,b=y
        N=np.exp(l)
        A=N-v*v/N
        U=1-np.cos(f)
        return np.array([r,(N*np.sin(f)-(N+v*v/N)*b*r)/A,b,
            (mu**2*l+g*N*(U+.5*(1+v*v/N**2)*r*r))/(1-v*v)])
    def bc(a,b):
        return [a[0]-np.pi,a[3],b[0]-2*np.pi,b[2]]
    x=np.linspace(0,40,501)
    y=old.sol(x) if old is not None else np.array([4*np.arctan(np.exp(x)),2/np.cosh(x),0*x,0*x])
    sol=solve_bvp(ode,bc,x,y,tol=2e-8,max_nodes=12000)
    if not sol.success or np.exp(sol.y[2].min())<=v:
        raise ValueError(f'continuation failed at {v}')
    return sol

def EP(sol,v,g):
    x=np.linspace(0,40,8001)
    f,r,l,b=sol.sol(x)
    N=np.exp(l)
    beta=1/g if g else 0
    angular=N*(.5*(1+(v/N)**2)*r**2+1-np.cos(f))
    clock=.5*beta*((1+v*v)*b*b+mu**2*l*l)
    ints=2*simpson(np.array([angular,clock,r*r/N,beta*b*b]),x=x)
    a,c,m,d=ints
    return dict(g=g,v=v,E=a+c,P=v*(m+d),angular=a,clock=c,angularInertia=m,
        clockInertia=d,N0=N[0],slope=r[0],residual=sol.rms_residuals.max())

def spectrum(sol,v,g,H,h,operator=False):
    # First variation of canonical dynamics in x-vt, periodic perturbations.
    x=np.arange(-H,H,h);n=len(x)
    f,r,l,b=sol.sol(abs(x))
    f=np.where(x<0,2*np.pi-f,f)
    N=np.exp(l)
    p=-v*r/N
    S=diags([np.ones(n-1),[1.]],[1,1-n],shape=(n,n),format='csr')
    I=eye(n)
    D=(8*(S-S.T)-(S@S-S.T@S.T))/(12*h)
    D2=(16*(S+S.T)-30*I-S@S-S.T@S.T)/(12*h*h)
    A=diags(N)
    U=.5*(p*p+r*r)+1-np.cos(f)
    # Symmetric discretisation of d_x(N d_x).
    K=(A@D2+D2@A-diags(D2@N))/2-diags(N*np.cos(f))
    W=D@diags(N*r)-diags(N*np.sin(f))
    mat=bmat([[v*D,A,diags(N*p),None],[K,v*D,W,None],
              [None,None,v*D,I],[g*W.T,-g*diags(N*p),D2-mu**2*I-g*diags(N*U),v*D]],format='csc')
    if operator:
        return mat.tocsr(),x
    values,Y=eigs(mat,k=14,sigma=.002j+0.001,which='LM',v0=np.random.default_rng(305).normal(size=4*n),tol=1e-10)
    rows=[]
    for j,z in enumerate(values):
        if z.imag<.01:continue
        y=Y[:,j]
        density=abs(y[:n])**2/N+abs(y[2*n:3*n])**2/g
        rows.append(dict(v=v,H=H,h=h,omega=z.imag,growth=z.real,threshold=mu*np.sqrt(1-v*v),
            inside=density[abs(x)<5].sum()/density.sum(),residual=np.linalg.norm(mat@y-z*y)))
    return sorted(rows,key=lambda a:a['omega'])

def main():
    rows=[];modes=[];profiles=[]
    for g in (0,.05):
        old=None
        for i in range(13):
            v=i/20
            try:sol=solve(v,g,old)
            except ValueError as exc:
                print(exc);break
            old=sol
            a=EP(sol,v,g)
            if i==0:rest=a.copy()
            plus=EP(solve(v+.0001,g,sol),v+.0001,g)
            minus=EP(solve(v-.0001,g,sol),v-.0001,g)
            a.update(group=(plus['E']-minus['E'])/(plus['P']-minus['P']),
                inv=(a['E']**2-a['P']**2)/rest['E']**2,
                action=(a['E']-v*a['P'])/rest['E'],
                matterClock=np.sqrt(a['N0']**2-v*v)/rest['N0'],sr=np.sqrt(1-v*v))
            rows.append(a);print(a,flush=True)
            if g and i in (0,4,8,10,12):
                for H,h in ((16,.0625),(32,.0625),(32,.03125)):
                    m=spectrum(sol,v,g,H,h)
                    modes.extend(m)
                    print(m[0],flush=True)
                for x in np.linspace(0,16,321):
                    f,r,l,b=sol.sol(x)
                    profiles.append(dict(v=v,x=x,f=f,fx=r,N=np.exp(l)))
            save('dispersion',rows)
        if modes:
            save('modes',modes);save('profiles',profiles)
if __name__=='__main__':
    main()
