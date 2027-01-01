"""Second variation of constrained mass for radial time-symmetric data."""
from phase284base import *
from scipy.linalg import eig_banded, solve_banded
from scipy.interpolate import CubicSpline

def hessian(label,R,n,live,sol=None,strength=k,rate=None,seed=False,share=None,
            lock=0.,relative_bound=False):
    if sol is None:sol=load(label)
    w=1-(cases[label] if share is None else share)
    Y=np.linspace(np.log(.0005),np.log(R),n+1)
    y=(Y[1:]+Y[:-1])/2
    dy=Y[1]-Y[0];r=np.exp(y)
    F,u,V,h,N,A,hy=fields(sol,y)
    q=charge(F);t=np.sqrt(w)*hy/r**2
    # local unknowns eta_L,z_L,eta_R,z_R. delta h=r^2 z / sqrt(w).
    e=np.array([.5,0,.5,0]);z=np.roll(e,1)
    de=np.array([-1.,0,1.,0])/dy;dz=np.roll(de,1)+2*z
    W=2*np.cos(2*F)+(qp(F)**2-2*np.sin(2*F)/np.pi*(q+w*h))/r**2
    if relative_bound:
        assert not live
        W-=lock*r**2*np.sin(F)**2
        w=1.  # Allow every fluctuating flux to screen, even the common vector.
    else:
        W+=lock*r**2*np.cos(2*F)
    def outer(a,b):return np.einsum('...i,...j->...ij',a,b)
    M=N[:,None,None]*(outer(de,de)+outer(dz,dz))+W[:,None,None]*outer(e,e)
    M+=np.sqrt(w)*qp(F)[:,None,None]*(outer(e,z)+outer(z,e))
    M+=r[:,None,None]**2*outer(z,z)
    if live:
        X=u[:,None]*e+t[:,None]*z
        P=u[:,None]*de+t[:,None]*dz
        M-=2*strength*N[:,None,None]*(outer(X,P)+outer(P,X))
    M*=(r*A*dy)[:,None,None]
    g=fields(sol,Y)
    norm=np.repeat(np.sqrt(np.exp(Y)*g[5]*dy),2)
    band=np.zeros((4,len(norm)))
    for i in range(4):
        for j in range(i+1):
            band[i-j,j:j+2*n:2]+=M[:,i,j]/(norm[i:i+2*n:2]*norm[j:j+2*n:2])
    ab=band[:,2:-2].copy()
    for i in range(1,4):ab[i,-i:]=0
    if rate is not None:
        # Kinetic measure r^3/(AN) divided by the static test norm rA.
        ab[0]+=np.repeat((rate*np.exp(Y[1:-1])/g[5][1:-1])**2/g[4][1:-1],2)
        if not seed:
            return eig_banded(ab,lower=True,select='i',select_range=(0,0),eigvals_only=True)[0]
    eig=eig_banded(ab,lower=True,select='i',select_range=(0,2),eigvals_only=True)
    # Inverse iteration in the original bandwidth avoids dense eigenvector storage.
    full=np.vstack([np.roll(ab[i],i) for i in [3,2,1]]+[ab])
    v=np.random.default_rng(284).normal(size=len(ab[0]))
    full[3]-=eig[0]-1e-5
    for _ in range(5):
        v=solve_banded((3,3),full,v)
        v/=np.linalg.norm(v)
    res=(ab[0]-eig[0])*v
    for i in [1,2,3]:
        res[i:]+=ab[i,:-i]*v[:-i]
        res[:-i]+=ab[i,:-i]*v[i:]
    assert np.linalg.norm(res)<1e-7
    direction=np.pad(v,(2,2))/norm
    return eig,Y,direction.reshape(-1,2)

def test_mass(label,Y,mode):
    # Reintegrate the nonlinear constraint with perturbed data, no Hessian terms.
    w=1-cases[label];sol=load(label)
    y=np.linspace(Y[0],Y[-1],32001);r=np.exp(y)
    F,u,V,h,N,A,hy=fields(sol,y)
    spline=CubicSpline(Y,mode)
    e,z=spline(y).T
    de,dz=spline(y,1).T
    factor=r**2/np.sqrt(w)
    def mass(b):
        phi=F+b*e
        T=(u+b*de)**2+w*(hy+b*factor*(dz+2*z))**2/r**4
        q=charge(phi)
        U=2*np.sin(phi)**2+(cases[label]*q*q+w*(q+h+b*factor*z)**2)/r**2
        # r C has derivative k r(T+U)-k T r C in y.
        integral=cumulative_simpson(k*T,x=y,initial=0)
        return (r[0]*(1-N[0])*np.exp(-integral[-1])/k+
                simpson(r*(T+U)*np.exp(integral-integral[-1]),x=y))
    m=mass(0)
    assert abs(m-r[-1]*(1-N[-1])/k)<1e-6
    rows=[]
    for b in [.001,.0005,.00025]:
        a,c=mass(b)-m,mass(-b)-m
        rows.append(dict(branch=label,amplitude=b,plus=a,minus=c,quadratic=(a+c)/(2*b*b),odd=(a-c)/(2*b)))
    return rows

if __name__=='__main__':
    rows=[];checks=[];shapes=[]
    for label in cases:
        for R,n in [(20,600),(20,1200),(40,1200),(40,2400)]:
            for live in (False,True):
                eig,y,u=hessian(label,R,n,live)
                rows.append(dict(branch=label,R=R,n=n,live=int(live),low=eig[0],second=eig[1],third=eig[2]))
                if R==40 and n==2400:
                    print(label,live,eig,flush=True)
                    if live:
                        t=test_mass(label,y,u)
                        print(t[-1],flush=True)
                        checks.extend(t)
                        for x,(e,z) in zip(y[::4],u[::4]):
                            shapes.append(dict(branch=label,r=np.exp(x),eta=e,z=z))
    save('radial',rows);save('variations',checks);save('vectors',shapes)
