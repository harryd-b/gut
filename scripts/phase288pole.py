"""Reduced radial Hessian in canonical coordinates and outgoing pole continuation."""
from phase288seed import *
import phase287 as rad
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from scipy.optimize import root

def coeff(x,percent,k=k):
    F,u,V,h,N,A,hy=fields(background(percent,k),np.log(x))
    s=percent/100;w=1-s;c=np.sqrt(w)
    b=A*N;q=charge(F);qf=qp(F)
    U=2*np.sin(F)**2+(s*q*q+w*(q+h)**2)/x**2
    br=A*(1-N-k*U)/x
    S=np.sin(2*F)+qf*(q+w*h)/x**2
    W=2*np.cos(2*F)+(qf*qf-2*np.sin(2*F)/np.pi*(q+w*h))/x**2
    base=np.array([br/x+A*W/x**2,-br/x+2*b/x**2+A,c*A*qf/x**2])
    G=x*br/b
    t=c*hy/x**2
    uy=S/N-(1+G)*u
    ty=(1-G)*t+c*(q+h)/N
    response=2*k*b/x**2*np.array([(G+1)*u*u+2*u*uy,(G-3)*t*t+2*t*ty,(G-1)*u*t+uy*t+u*ty])
    return b,base,response

def exterior(percent,k=k):
    r=80
    C=background(percent,k)(np.log(r))[4]
    rad.E=k*percent/100
    rad.D=C*r+rad.E/r
    rad.impedance.cache_clear()

def find(percent,live,dr,R,guess,vector=False,strength=k):
    exterior(percent,strength)
    x=np.arange(1,round(R/dr)+1)*dr
    b,p,d=coeff(x,percent,strength)
    f,g,j=p+live*d
    weight=np.full(len(x),dr);weight[-1]*=.5
    edge=-coeff(x-dr/2,percent,strength)[0]/dr
    diag=-edge.copy();diag[:-1]-=edge[1:]
    side=np.zeros(2*len(x)-1);side[::2]=weight*j
    lower=np.repeat(edge[1:],2)
    src=np.zeros(2*len(x))
    src[1::2]=weight*x*x*np.exp(-x)
    def solve(s,output=False):
        freq=complex(*s)
        main=diag[:,None]+weight[:,None]*(np.column_stack([f,g])-(freq**2/b)[:,None])
        main[-1]-=[rad.impedance(R,freq,m,1) for m in (0,1)]
        mat=diags([lower,side,main.ravel(),side,lower],[-2,-1,0,1,2],format='csc')
        y=splu(mat,permc_spec='NATURAL').solve(src)
        if output:return y
        z=1/(src@y)
        return [z.real,z.imag]
    res=root(solve,[guess.real,guess.imag],tol=1e-10)
    om=complex(*res.x)
    v=solve(res.x,True)
    residual=np.linalg.norm(src)/np.linalg.norm(v)
    print(percent,live,dr,R,om,residual,flush=True)
    assert residual<1e-7 and om.imag<0 and om.real<1
    if vector:return x,v.reshape(-1,2),om
    return dict(percent=percent,live=live,dr=dr,R=R,omega=om.real,gamma=-om.imag,
                lifetime=-1/om.imag,drive=om.real/3,residual=residual)

if __name__=='__main__':
    rows=[]
    for p in (25,24,26):
        guess=.923939-.008325j
        for live in np.linspace(0,1,11):
            a=find(p,live,.01,48,guess)
            rows.append(a);guess=complex(a['omega'],-a['gamma'])
            write('poles',rows)
        for h,R in [(.02,48),(.005,48),(.005,32),(.005,72),(.0025,48)]:
            rows.append(find(p,1,h,R,guess))
        write('poles',rows)
