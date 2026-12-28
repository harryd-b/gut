"""Axial transverse probes. Numerov outgoing inverse Green function at well minimum."""
from phase292ray import np,save,target,k,CubicSpline,metric
from scipy.integrate import cumulative_simpson,quad
from scipy.optimize import brentq,minimize_scalar,root
from scipy.linalg import solve_banded

def grid(p,g,h,R):
    r=np.linspace(.001,R+1,50001)
    q,b,_=metric(r,p,g)
    x=cumulative_simpson(1/b,x=r,initial=0)
    X=np.arange(h,np.interp(R,r,x),h)
    return X,CubicSpline(x,r)(X),CubicSpline(x,q)(X)

def solve(p,g,h,R,ell,m,data):
    x,r,q=data
    L=np.sqrt(ell*(ell+1))
    v=q*q*(L**2+(m*r)**2)
    spline=CubicSpline(x,v)
    roots=spline.derivative().roots(extrapolate=False)
    extrema=roots[(np.interp(roots,x,r)>.3)&(np.interp(roots,x,r)<.9)]
    row=dict(s=p/100,kappa=g,h=h,R=R,ell=ell,mass=m,capacity=None,bottom=None,top=None,
             omega=None,gamma=None,inside=False,orbitRetention=None,angularRate=None,defect=None,residual=None,
             fluxGamma=None,innerFraction=None,slipCycles=None)
    if len(extrema)!=2:return row
    a,b=extrema
    low,high=spline(a),spline(b)
    left=brentq(lambda z:spline(z)-high,x[0],a)
    def action(E):
        lo=brentq(lambda z:spline(z)-E,left-1e-8,a)
        hi=brentq(lambda z:spline(z)-E,a,b)
        return quad(lambda z:np.sqrt(max(0,E-spline(z))),lo,hi,epsabs=1e-8)[0]
    cap=action(high)/np.pi
    row.update(capacity=cap,bottom=np.sqrt(low),top=np.sqrt(high))
    if cap<.28:return row
    guess=np.sqrt(brentq(lambda E:action(E)-np.pi/2,low,high)) if cap>.5 else np.sqrt(low+np.sqrt(spline(a,2)/2))
    j=np.searchsorted(x,a)
    rhs=np.zeros(len(v),complex);rhs[j]=1
    mat=np.zeros((3,len(v)),complex)
    mat[0,1:]=mat[2,:-1]=1
    def match(z):
        w=complex(*z)
        K=w*w-v
        f=1+h*h*K/12
        mat[1]=10-12/f
        # outgoing WKB ratio of transformed amplitudes at last two sites
        p1,p2=np.sqrt(K[-2:])
        ratio=np.sqrt(p1/p2)*np.exp(.5j*h*(p1+p2))*f[-1]/f[-2]
        mat[1,-1]=-1/ratio
        G=solve_banded((1,1),mat,rhs,check_finite=False)[j]
        val=1/(h*G)
        return [val.real,val.imag]
    sol=root(match,[guess,-.001],tol=1e-11)
    w,gamma=sol.x[0],-sol.x[1]
    err=np.linalg.norm(match(sol.x))
    assert err<1e-6 and abs(w-guess)<.3 and gamma>0,(row,sol)
    psi=solve_banded((1,1),mat,rhs)/(1+h*h*((w-1j*gamma)**2-v)/12)
    psi/=psi[j]
    d=np.searchsorted(r,2.)
    dp=(psi[d-2]-8*psi[d-1]+8*psi[d+1]-psi[d+2])/(12*h)
    norm=np.trapezoid(abs(psi[:d+1])**2,x[:d+1])
    flux=(psi[d].conjugate()*dp).imag/(2*w*norm)
    row.update(fluxGamma=flux,innerFraction=np.trapezoid(abs(psi[x<=b])**2,x[x<=b])/norm,
               slipCycles=w/np.interp(a,x,q)-ell)
    row.update(omega=w,gamma=gamma,inside=bool(low<w*w<high),orbitRetention=np.exp(-gamma*2*np.pi*ell/w),
               angularRate=w/ell,defect=w-guess,residual=err)
    return row

if __name__=='__main__':
    rows=[]
    for p,g in [(target,k),(23.6,k),(23.7023,k),(24,k),(25,k),(26,k),(28,k),(target,.1898),(target,.1902)]:
        main=p==target and g==k
        for h,R in ([(.004,12),(.002,12),(.002,20)] if main else [(.002,12)]):
            data=grid(p,g,h,R)
            for ell in ([1,2,3,4,5,6,7,8,9,10,11,12,16,20,24,32,40,48,64] if main else [16,32,48]):
                for m in (0,1):
                    result=solve(p,g,h,R,ell,m,data)
                    rows.append(result)
                    if m==0:print(p,g,h,R,ell,result['capacity'],result['omega'],result['gamma'],flush=True)
            save('waves',rows)
