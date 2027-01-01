"""Supplementary Einstein constraints with a static electric Proca potential."""
from phase282core import *
def sources(r,z,s,lock=0.):
    F,u,V,h,C,a=z
    N=1-C; A=np.exp(a)
    q=charge(F)
    U=2*np.sin(F)**2+(s*q**2+(1-s)*(q+h)**2)/r**2
    P=(1-s)*(r*V/A)**2/N
    S=np.sin(2*F)+qp(F)*(q+(1-s)*h)/r**2
    U+=lock*r**2*np.sin(F)**2
    S+=lock*r**2*np.sin(F)*np.cos(F)
    return N,A,U,P,S

def step(s,k,lo,hi,tol,prev,lapse=None,lock=0.):
    def ode(y,z,param=None):
        strength=k if param is None else param[0]
        F,u,V,h,C,a=z
        r=np.exp(y)
        N,A,U,P,S=sources(r,z,s,lock)
        return np.array([u,S/N-(1+(C-strength*U)/N)*u,-A*(charge(F)+h)/r,
                         -r**3*V/(A*N),strength*(N*u*u+U+P)-C,strength*(u*u+P/N)])
    def bc(a,b,param=None):
        strength=k if param is None else param[0]
        core=(1-s)*(lo*a[2]*np.exp(-a[5]))**2/3
        x=hi*np.sqrt(lock)
        return [a[1]-a[0]+np.pi,b[1]+(2+x*x/(1+x))*b[0],a[3]+lo**3*a[2]*np.exp(-a[5])/3,
                charge(b[0])+b[3]-hi*(1+hi)*b[2],a[4]-strength*(a[1]**2+core),b[5]]+([] if param is None else [a[5]-np.log(lapse)])
    y=np.linspace(np.log(lo),np.log(hi),801)
    z=prev.sol(y)
    if len(z)==4:z=np.vstack([z,np.zeros((2,len(y)))])
    sol=solve_bvp(ode,bc,y,z,p=None if lapse is None else [k],tol=tol,max_nodes=50000)
    assert sol.success,sol.message
    return sol

def record(s,k,lo,hi,sol,lock=0.):
    y=np.linspace(np.log(lo),np.log(hi),20001)
    r=np.exp(y)
    F,u,V,h,C,a=z=sol.sol(y)
    N,A,U,P,S=sources(r,z,s,lock)
    tail=s/hi+2*hi*F[-1]**2
    mass=(hi*C[-1]/k+tail)/2
    integral=(lo*C[0]/k+simpson(r*(N*u*u+U+P),x=y)+tail)/2
    half=np.exp(brentq(lambda y:sol.sol(y)[0]-np.pi/2,y[0],y[-1]))
    assert min(N)>0 and min(A)>0 and abs(mass-integral)<1e-6 and abs(charge(F[-1])-1)<1e-6
    return dict(s=s,kappa=k,outer=hi,massRatio=mass/(4*np.pi),half=half,
                minN=min(N),center=A[0]*np.sqrt(N[0]),integralError=abs(mass-integral),
                degree=charge(F[-1])-charge(F[0]),residual=max(sol.rms_residuals))

if __name__=='__main__':
    rows=[]
    ref=np.genfromtxt(root.parent/'phase169'/'branch.csv',names=True,delimiter=',')
    for lo,hi,tol in [(1e-4,40,2e-7),(5e-5,80,1e-8)]:
        for s in [.25,.5,.75,1.]:
            sol=solve(s,lo,hi,tol)
            for idx in range(1,21):
                k=idx/100
                try:
                    with np.errstate(all='ignore'):
                        sol=step(s,k,lo,hi,tol,sol)
                except AssertionError as exc:
                    print('unresolved',s,k,hi,exc,flush=True)
                    break
                t=record(s,k,lo,hi,sol)
                if idx not in (5,20):
                    if idx>=15:print('intermediate',s,k,t['minN'],flush=True)
                    continue
                if s==1:
                    b=ref[ref['kappa']==k][0]
                    assert max(abs(4*np.pi*t['massRatio']-b['mass']),abs(t['center']-b['center']),
                               abs(t['half']-b['half_radius']))<1e-5
                rows.append(t)
                print(s,k,hi,t['massRatio'],t['center'],t['minN'],flush=True)
    for x in [t for t in rows if t['outer']==40]:
        y=next(t for t in rows if t['outer']==80 and t['s']==x['s'] and t['kappa']==x['kappa'])
        assert all(abs(x[k]/y[k]-1)<1e-4 for k in ['center','minN','massRatio','half'])
    save('gravity',rows)
