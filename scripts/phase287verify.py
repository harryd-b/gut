"""Continuum collocation and leading Fourier coefficients with a pathway control."""
from phase287 import *
from scipy.integrate import solve_bvp
from scipy.interpolate import CubicSpline

def collocate(R):
    guess=.92393-.00832j
    obj=Problem(guess,.01,R,1,1,.4)
    src=np.zeros((len(obj.r),2))
    src[:,1]=obj.weight*obj.r**2*np.exp(-obj.r)
    v=obj.lu[1].solve(src.ravel()).reshape(-1,2)
    spline=CubicSpline(np.r_[0,obj.r],np.vstack([[0,0],v]),bc_type=((1,np.zeros(2)),'not-a-knot'))
    r=np.r_[np.geomspace(.001,1,150,endpoint=False),np.linspace(1,R,500)]
    def potentials(x):
        F,u,V,h,N,A,hy=fields(sol,np.log(x))
        b=A*N;q=charge(F);qf=qp(F)
        U=2*np.sin(F)**2+(.25*q*q+w*(q+h)**2)/x**2
        br=A*(1-N-k*U)/x
        W=2*np.cos(2*F)+(qf*qf-2*np.sin(2*F)/np.pi*(q+w*h))/x**2
        return b,br/x+A*W/x**2,-br/x+2*b/x**2+A,c*A*qf/x**2
    b=potentials(r)[0]
    Y=np.vstack([spline(r).T,b*spline(r,1).T])
    Y/=Y[1,0]/r[0]**2
    def rhs(x,y,p):
        B,f,g,j=potentials(x)
        u,v,t,l=y
        return np.array([t/B,l/B,(f-p[0]**2/B)*u+j*v,(g-p[0]**2/B)*v+j*u])
    def boundary(a,d,p):
        return np.r_[a[2:]-2*b[0]*a[:2]/r[0],
                     d[2:]-np.array([impedance(R,p[0],m,1) for m in (0,1)])*d[:2],
                     a[1]/r[0]**2-1]
    def split(y):return np.concatenate([y.real,y.imag])
    def join(v):
        x,y=np.split(v,2)
        return x+1j*y
    result=solve_bvp(lambda x,y,p:split(rhs(x,join(y),join(p))),
                     lambda a,d,p:split(boundary(join(a),join(d),join(p))),
                     r,split(Y),p=[guess.real,guess.imag],tol=1e-7,max_nodes=30000)
    print(result.message,result.p,flush=True)
    assert result.success and abs(complex(*result.p)-guess)<2e-5
    return dict(R=R,real=result.p[0],imag=result.p[1],residual=max(result.rms_residuals))

def leading(freq,width,h=.005):
    obj=Problem(freq,h,48,4,1,width)
    # Positive harmonics only. At order j, the jth harmonic cannot contain negative frequencies.
    x=np.zeros((5,len(obj.r),2),complex)
    rhs=np.zeros_like(x[0]);rhs[:,0]=obj.drive/2
    x[1]=obj.lu[1].solve(rhs.ravel()).reshape(-1,2)
    def term(j):
        f=x[:,:,0]/obj.r;z=x[:,:,1]/obj.r
        p=f.copy()
        q=np.zeros_like(f);a=np.zeros_like(f);sn=np.zeros_like(f)
        def mul(y,t):
            return np.array([sum((y[i]*t[l-i] for i in range(l+1))) for l in range(5)])
        for i,(sj,qj,pj) in enumerate(obj.coeff[:4]):
            q+=qj*p;a+=pj*p
            if i:sn+=sj*p
            p=mul(p,f)
        F=sn+obj.base*(a-obj.coeff[0][2]*f)+(obj.qf*(q-obj.qf*f)+mul(a,q))/obj.r**2+c*mul(z,a)
        source=-obj.scale[:,None]*np.column_stack([F[j],c*(q[j]-obj.qf*f[j])])
        return obj.lu[j].solve(source.ravel()).reshape(-1,2)
    def power(j,v):
        return 4*j*freq*obj.L[j,1].imag*abs(v[-1,1])**2*.005**(2*j)
    x[2]=term(2)
    omit=power(4,term(4))
    x[3]=term(3)
    return dict(freq=freq,width=width,dr=h,leading3=power(3,x[3]),leading4=power(4,term(4)),omit3=omit)

if __name__=='__main__':
    save('collocation',[collocate(R) for R in [32,48]])
    rows=[leading(f,d) for d in (.4,.6) for f in [.304,.306,.307,.308,.3085,.309,.3095,.310,.311,.312,.314,.334,.34,.35,.36,.38]]
    save('pathway',rows)
