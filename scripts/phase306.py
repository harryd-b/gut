"""Moving Phase 282 Einstein solution. Signature -+++ throughout."""
from phase288seed import background,fields,charge,np,csv,folder
from scipy.optimize import root,brentq
from scipy.integrate import quad
from functools import lru_cache
out=folder.parent/'phase306'
out.mkdir(exist_ok=True)
s=.2375
k=.19
G=4*np.pi*k
def save(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

@lru_cache(None)
def state():
    return background(23.75,k)

@lru_cache(None)
def mass():
    F,u,V,h,C,a=state()(np.log(80))
    return (80*C/k+s/80+160*F**2)/(8*np.pi)

def chart(v):
    def equations(y):
        a,b,d=y
        return [a*a-d*d*v*v-1,a*b+d*d*v,d*d-b*b-1]
    result=root(equations,[1,-v,1],tol=1e-12)
    a,b,d=result.x
    assert max(abs(result.fun))<1e-11 and a>0 and d>0
    J=np.eye(4)
    J[0,[0,3]]=a,b
    J[3,[0,3]]=-d*v,d
    return J

def metric(X,J,exterior=False,matter=False):
    Y=X@J.T
    r=np.linalg.norm(Y[...,1:],axis=-1)
    n=Y[...,1:]/r[...,None]
    nn=n[...,None]*n[...,None,:]
    if exterior:
        N=1-2*G*mass()/r+k*s/r**2
        A=np.ones_like(N)
    else:
        F,u,V,h,N,A,_=fields(state(),np.log(r))
    g=np.zeros(X.shape+(4,))
    g[...,0,0]=-A*A*N
    g[...,1:,1:]=np.eye(3)+(1/N-1)[...,None,None]*nn
    if matter:
        q=charge(F)
        U=N*u*u
        W=2*np.sin(F)**2
        E=(s*q*q+(1-s)*(q+h)**2)/r**2
        H=(1-s)*(r*V/A)**2/N
        rho=U+W+E+H
        pr=U-W-E+H
        pt=-U+E+H
        g[...,0,0]=A*A*N*rho
        g[...,1:,1:]=pt[...,None,None]*np.eye(3)+(pr/N-pt)[...,None,None]*nn
        g*= (k/r**2)[...,None,None]
    return J.T@g@J

def derivative(fun,X,h):
    shift=np.eye(4)*h
    return np.stack([(fun(X-2*a)-8*fun(X-a)+8*fun(X+a)-fun(X+2*a))/(12*h) for a in shift],axis=-3)

def connection(g,d):
    # d[...,i,j,k] = partial_i g_jk
    return .5*np.einsum('...al,...ijl->...aij',np.linalg.inv(g),
        d+d.swapaxes(-3,-2)-np.moveaxis(d,-3,-1))

def check(J,step):
    directions=np.array([[.8,0,.6],[0,0,1.],[.6,.8,0.]])
    points=np.array([[0,*(r*n)] for r in (.15,.355,.52,.9,1.7,3.) for n in directions])
    X=points@np.linalg.inv(J.T)
    h=step
    fun=lambda x:metric(x,J)
    def gamma(x):
        return connection(fun(x),derivative(fun,x,h))
    g=fun(X);inv=np.linalg.inv(g);c=gamma(X)
    dc=np.stack([(gamma(X-2*a)-8*gamma(X-a)+8*gamma(X+a)-gamma(X+2*a))/(12*h)
                 for a in np.eye(4)*h],axis=1)
    ric=(np.einsum('na aij->nij',dc)-np.einsum('nj aia->nij',dc)
         +np.einsum('naab,nbij->nij',c,c)-np.einsum('najb,nbia->nij',c,c))
    ein=ric-.5*g*np.einsum('nij,nij->n',ric,inv)[:,None,None]
    expected=metric(X,J,matter=True)
    normal=-inv[:,:,0]/np.sqrt(-inv[:,0,0])[:,None]
    res=ein-expected
    norm=lambda z:np.linalg.norm(z.reshape(len(z),-1),axis=1)
    con=np.einsum('ni,nij->nj',normal,res)
    return dict(step=step,error=max(norm(res)/norm(expected)),
                hamiltonian=max(abs((normal*con).sum(1))/norm(expected)),
                momentum=max(norm(con[:,1:])/norm(expected)))

def surface(J,R,n=80):
    z,w=np.polynomial.legendre.leggauss(n)
    normals=np.column_stack([np.sqrt(1-z*z),z*0,z])
    X=R*np.column_stack([z*0,normals])
    fun=lambda x:metric(x,J,exterior=True)
    g=fun(X)
    d=derivative(fun,X,R*.001)
    alpha=1/np.sqrt(-np.linalg.inv(g)[:,0,0])
    K=-alpha[:,None,None]*connection(g,d)[:,0,1:,1:]
    spatial=g[:,1:,1:]
    K-=spatial*np.einsum('nij,nij->n',np.linalg.inv(spatial),K)[:,None,None]
    grad=d[:,1:,1:,1:]
    integrand=np.einsum('njij->ni',grad)-np.einsum('nijj->ni',grad)
    E=R**2*(w@(normals*integrand).sum(1))/(8*G)
    P=R**2*(w@(normals*K[:,2,:]).sum(1))/(4*G)
    return E,P

def main():
    sol=state()
    R=brentq(lambda r:sol(np.log(r))[0]-np.pi/2,.01,2)
    def length(r,v):
        _,_,_,_,N,A,_=fields(sol,np.log(max(r,5e-5)))
        return np.sqrt(1/N-v*v*N*A*A)
    proper=lambda v:quad(length,0,R,args=(v,),epsabs=1e-9)[0]
    tests=[];shells=[];rows=[];clocks=[]
    poles=np.genfromtxt(out.parent/'phase305'/'poles.csv',delimiter=',',names=True)
    for v in (0,.1,.2,.3,.4,.5,.6,.7,.8,.9):
        J=chart(v)
        if v in (0,.5,.9):
            for h in (.002,.001,.0005,.00025):
                tests.append(dict(v=v,**check(J,h)))
            print(tests[-1],flush=True)
        for n in (48,96):
            radii=np.array([100.,200.,400.,800.,1600.,3200.])
            vals=np.array([surface(J,r,n) for r in radii])
            shells.extend(dict(v=v,n=n,R=r,E=e,P=p) for r,(e,p) in zip(radii,vals))
            E,P=np.polynomial.polynomial.polyfit(100/radii,vals,3)[0]
            shells.append(dict(v=v,n=n,R='infinity',E=E,P=P))
        rate=J[0,0]+J[0,3]*v
        x=np.array([0.,0.,0.,R/J[3,3]])
        g=metric(x,J)
        lapse=1/np.sqrt(-np.linalg.inv(g)[0,0])
        shift=g[0,3]/g[3,3]
        slopes=-shift+np.array([-1,1])*lapse/np.sqrt(g[3,3])
        for pole in poles[(poles['isolated']==0)&(((poles['l']==1)&(poles['h']==.02))|((poles['l']==2)&(poles['h']==.01)))]:
            clocks.append(dict(v=v,l=pole['l'],rest=pole['frequency'],frequency=pole['frequency']*rate,
                               decay=pole['decay']*rate,cycles=pole['frequency']/(2*np.pi*pole['decay'])))
        rows.append(dict(v=v,E=E,P=P,mass=mass(),invariant=(E**2-P**2)/mass()**2,
              coordinateRadius=x[-1],coordinateRatio=1/J[3,3],properRatio=proper(v)/proper(0),
              clockRatio=rate,actionRatio=(E-v*P)/mass(),lapse=lapse,shift=shift,
              minus=slopes[0],plus=slopes[1]))
    for name,data in [('einstein',tests),('shells',shells),('gravity',rows),('clocks',clocks)]:
        save(name,data)
    print(rows[-1])
if __name__=='__main__':
    main()
