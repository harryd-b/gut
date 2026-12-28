"""Periodic radial response. Fourier convention exp(-i n omega t), both signs included."""
from phase284base import load,fields,charge,qp,k,previous,np,csv
from scipy.integrate import solve_ivp
from scipy.sparse import diags
from scipy.sparse.linalg import splu
from functools import lru_cache
from math import factorial
root=previous.parent/'phase287'
root.mkdir(exist_ok=True)
sol=load('A')
w=.75
c=np.sqrt(w)
D=k*8*np.pi*.12564382599332813
E=k*.25

def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)

@lru_cache(None)
def impedance(R,omega,m,far):
    # L=b u'/u. Exterior b=1-D/r+E/r^2. Expand b L'=V-omega^2-L^2.
    if omega==0 and m==0:
        def dc(r,L):
            B=1-D/r+E/r**2
            return 2/r**2+(D/r**2-2*E/r**3)/r-L**2/B
        return solve_ivp(dc,(R*far*10,R),[-1/(R*far*10)],rtol=1e-10,atol=1e-13).y[0,-1]
    K=(np.sqrt(complex(omega**2-m)) if omega.real>m else
       1j*np.sqrt(complex(m-omega**2)))
    if abs(K)<1e-7:raise ValueError('threshold excluded')
    B=np.array([1,-D,E])
    W=[0,0,2,D,-2*E] if not m else [1,0,2,-3*D,4*E]
    V=np.convolve(B,W)
    a=[1j*K]
    for j in range(1,11):
        rhs=V[j] if j<len(V) else 0
        rhs+=sum(B[i]*(j-1-i)*a[j-1-i] for i in range(min(3,j-1)))
        rhs-=sum(a[i]*a[j-i] for i in range(1,j))
        a.append(rhs/(2*a[0]))
    start=max(R,far*max(14/abs(K),4*D*m/abs(K)**2))
    L=np.polynomial.polynomial.polyval(1/start,a)
    if start==R:return L
    def exterior(r,x):
        return (np.polynomial.polynomial.polyval(1/r,V)-omega**2-x*x)/(1-D/r+E/r**2)
    result=solve_ivp(exterior,(start,R),[L],method='DOP853',rtol=2e-10,atol=2e-12)
    if not result.success:raise RuntimeError(result.message)
    return result.y[0,-1]

class Problem:
    def __init__(self,omega,dr,R,H,far,width):
        self.omega=omega;self.dr=dr;self.H=H
        r=self.r=np.arange(1,round(R/dr)+1)*dr
        F,u,V,h,N,A,hy=fields(sol,np.log(r))
        b=self.b=A*N
        q=charge(F);qf=qp(F)
        U=2*np.sin(F)**2+(.25*q*q+w*(q+h)**2)/r**2
        br=A*(1-N-k*U)/r
        W=2*np.cos(2*F)+(qf*qf-2*np.sin(2*F)/np.pi*(q+w*h))/r**2
        pot=np.stack([br/r+A*W/r**2,-br/r+2*b/r**2+A],axis=1)
        self.weight=np.full(len(r),dr);self.weight[-1]*=.5
        off=fields(sol,np.log(r-dr/2))
        edge=-(off[4]*off[5])/dr
        diag=-edge.copy();diag[:-1]-=edge[1:]
        cross=self.weight*A*c*qf/r**2
        side=np.zeros(2*len(r)-1);side[::2]=cross
        lower=np.repeat(edge[1:],2)
        self.lu=[];self.L=[]
        for j in range(H+1):
            freq=j*omega
            L=np.array([impedance(R,freq,m,far) for m in (0,1)])
            main=(diag[:,None]+self.weight[:,None]*(pot-(freq**2/b)[:,None])).astype(complex)
            main[-1]-=L
            mat=diags([lower,side,main.ravel(),side,lower],[-2,-1,0,1,2],format='csc')
            self.lu.append(splu(mat,permc_spec='NATURAL'))
            self.L.append(L)
        self.L=np.array(self.L)
        self.drive=self.weight*(r/width)**2*np.exp(-.5*(r/width)**2)
        # Polynomial increments in f avoid subtracting the static and linear terms.
        self.coeff=[]
        for j in range(1,11):
            sj=2**j*np.sin(2*F+j*np.pi/2)/factorial(j)
            qj=sj/(2*np.pi) if j>1 else qf
            pj=2**j*np.cos(2*F+j*np.pi/2)/(np.pi*factorial(j))
            self.coeff.append((sj,qj,pj))
        self.base=(q+w*h)/r**2
        self.qf=qf;self.scale=self.weight*A/r

    def residual(self,x):
        nt=4*self.H+4
        real=np.fft.irfft(x,n=nt,axis=0,norm='forward')
        f=real[:,:,0]/self.r
        Z=real[:,:,1]/self.r
        if np.max(abs(f))>.1:raise RuntimeError('outside weak response')
        s=q=p=0.
        for sj,qj,pj in self.coeff[:0:-1]:
            s=s*f+sj;q=q*f+qj;p=p*f+pj
        q*=f*f;p*=f*f
        dp=p+self.coeff[0][2]*f
        real[:,:,0]=s*f*f+p*self.base+(self.qf*q+dp*(self.qf*f+q))/self.r**2+c*Z*dp
        real[:,:,1]=c*q
        return np.fft.rfft(real,axis=0,norm='forward')[:self.H+1]*self.scale[None,:,None]

    def run(self,amp,linear=False):
        x=np.zeros((self.H+1,len(self.r),2),complex)
        for it in range(60):
            rhs=-self.residual(x) if it else np.zeros_like(x)
            rhs[1,:,0]+=amp*self.drive/2
            y=np.stack([lu.solve(z.ravel()).reshape(-1,2) for lu,z in zip(self.lu,rhs)])
            err=max(np.max(abs(y[j]-x[j]))/max(np.max(abs(y[j])),1e-24) for j in range(5))
            x=y
            if linear or err<1e-7:break
        else:raise RuntimeError((self.omega,amp,err))
        work=2*self.omega*amp*(self.drive@x[1,:,0].imag)
        flux=4*self.omega*np.arange(self.H+1)[:,None]*self.L.imag*abs(x[:,-1])**2
        balance=abs(work-flux.sum())/abs(work)
        assert work>0 and balance<.01
        row=dict(work=work,balance=balance,iterations=it+1,change=err,
                 core=2*max(abs(x[1,:,0]/self.r)),totalZ=flux[:,1].sum())
        for j in range(1,5):
            row[f'F{j}'],row[f'Z{j}']=flux[j]
            if j<3:continue
            for R in (8,16,32):
                i=round(R/self.dr)-1
                row[f'Z{j}r{R}']=4*j*self.omega*(self.b[i]+self.b[i+1])/2/self.dr*(x[j,i,1].conjugate()*x[j,i+1,1]).imag
                row[f'amp{j}r{R}']=2*abs(x[j,i,1])/R
        return row

def test(freq,amp=.005,dr=.02,R=48,H=5,far=1,width=.4,linear=False):
    p=Problem(freq,dr,R,H,far,width)
    return dict(freq=freq,amp=amp,dr=dr,R=R,H=H,far=far,width=width,linear=linear,**p.run(amp,linear))
if __name__=='__main__':
    for freq in [.28,.33,.332,.334,.35,.39]:print(test(freq),flush=True)
