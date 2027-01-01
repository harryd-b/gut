"""Independent linearised radial field equations with live Einstein constraints."""
from phase284stability import *
from scipy.integrate import solve_bvp,cumulative_simpson
sol=load('B')
w=.75
def rhs(y,X,param):
    eta,xi,flux,other,da=X
    F,u,V,h,N,A,hy=fields(sol,y)
    r=np.exp(y);B=A*N
    d=da-2*k*(u*eta+w*hy*xi/r**4)
    ey=flux/(r*B)-d*u
    xy=other*r**3/B-d*hy
    ay=2*k*(u*ey+w*hy*xy/r**4)
    q=charge(F);qf=qp(F)
    S=np.sin(2*F)+qf*(q+w*h)/r**2
    W=2*np.cos(2*F)+(qf*qf-2*np.sin(2*F)/np.pi*(q+w*h))/r**2
    f=r*A*(W*eta+w*qf*xi/r**2+da*S)+param[0]**2*r**3*eta/B
    g=A/r*(qf*eta+xi+da*(q+h))+param[0]**2*xi/(r*B)
    return np.array([ey,xy,f,g,ay])
rows=[]
for R in [20,40,60]:
    _,y,z=hessian('B',R,900,True,rate=.345,seed=True)
    F,u,V,h,N,A,hy=fields(sol,y)
    r=np.exp(y);B=A*N
    eta=z[:,0];xi=z[:,1]*r**2/np.sqrt(w)
    ey=np.gradient(eta,y);xy=np.gradient(xi,y)
    da=cumulative_simpson(2*k*(u*ey+w*hy*xy/r**4),x=y,initial=0)
    da-=da[-1]
    d=da-2*k*(u*eta+w*hy*xi/r**4)
    guess=np.array([eta,xi,r*B*(ey+d*u),B*(xy+d*hy)/r**3,da])
    guess/=guess[2,0]
    def bc(a,b,p):return [a[0],a[1],b[0],b[1],b[4],a[2]-1]
    out=solve_bvp(rhs,bc,y,guess,p=[.345],tol=1e-6,max_nodes=50000)
    assert out.success,out.message
    print(R,out.p,max(out.rms_residuals),flush=True)
    rows.append(dict(R=R,rate=out.p[0],residual=max(out.rms_residuals),nodes=len(out.x)))
assert abs(rows[-1]['rate']-read('growth')['rate'][-1])<1e-4
save('linear',rows)
