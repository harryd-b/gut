"""Static degree-one continuation with two canonically normalised vector poles."""
from phase161 import charge,qp,trial
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp,simpson
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq
import csv
root=Path(__file__).resolve().parents[1]/'data'/'phase282'
root.mkdir(exist_ok=True)
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def solve(s,lo,hi,tol,seed=None):
    def ode(y,z):
        F,u,V,h=z
        r=np.exp(y);q=charge(F)
        return np.array([u,np.sin(2*F)-u+qp(F)*(q+(1-s)*h)/r**2,-(q+h)/r,-r**3*V])
    def bc(a,b):
        return [a[1]-a[0]+np.pi,b[1]+2*b[0],a[3]+lo**3*a[2]/3,
                charge(b[0])+b[3]-hi*(1+hi)*b[2]]
    y=np.linspace(np.log(lo),np.log(hi),601)
    r=np.exp(y)
    if seed is None:
        z=np.vstack([trial(r/.4),np.exp(-r)/np.sqrt(r*r+.12),-r**3/(1+r**3)])
    else:z=seed.sol(y)
    sol=solve_bvp(ode,bc,y,z,tol=tol,max_nodes=50000)
    assert sol.success,sol.message
    return sol

def assess(sol,s,lo,hi):
    y=np.linspace(np.log(lo),np.log(hi),24001)
    r=np.exp(y)
    F,u,V,h=sol.sol(y)
    q=charge(F);p=q+h
    dq=qp(F)*u
    def I(f):return simpson(f,x=y)
    grad=I(r*(u*u+2*np.sin(F)**2))+lo*u[0]**2+2*hi*F[-1]**2
    coul=I(q*q/r)+1/hi
    mass=I(r**3*V**2)
    yuk=I(p*p/r)+mass+hi*(1+hi)*V[-1]**2
    vir=abs(grad-s*coul-(1-s)*(yuk+2*mass))/grad
    err=abs(yuk-I(dq*V))
    E=grad+s*coul+(1-s)*yuk
    R=np.exp(brentq(lambda z:sol.sol(z)[0]-np.pi/2,y[0],y[-1]))
    # Dropping the positive nonlocal variation of the massive potential
    # bounds the radial quadratic form from below.
    W=2*np.cos(2*F)+(s*qp(F)**2-2*np.sin(2*F)/np.pi*(q+(1-s)*h))/r**2
    def low(stride):
        dy=(y[1]-y[0])*stride
        d=2/dy**2+.25+W[::stride][1:-1]
        return eigh_tridiagonal(d,-np.ones(len(d)-1)/dy**2,select='i',select_range=(0,0),eigvals_only=True)[0]
    a,b=low(8),low(4)
    row=dict(s=s,inner=lo,outer=hi,degree=I(dq),half=R,gradient=grad,coulomb=coul,
             screened=yuk,energy=E,massRatio=E/(8*np.pi),alphaModel=s/(4*np.pi),
             virial=vir,fieldError=err,bvp=max(sol.rms_residuals),boundCoarse=a,boundFine=b,
             coreV=V[0],minDensity=min(dq),maxFluxError=max(abs(p-q-h)))
    assert abs(row['degree']-1)<1e-5 and vir<1e-5 and err<1e-5 and row['bvp']<1e-6
    return row,[dict(s=s,r=x,F=f,q=z,screenedFlux=t,V=v,logDensity=w) for x,f,z,t,v,w in zip(*[a[::60] for a in [r,F,q,p,V,dq]])]
if __name__=='__main__':
    rows=[];profiles=[]
    for lo,hi,tol in [(1e-4,40,2e-7),(5e-5,80,1e-8)]:
        sol=None
        for s in [1.,.75,.5,.25]:
            sol=solve(s,lo,hi,tol,sol)
            row,pr=assess(sol,s,lo,hi)
            rows.append(row)
            print(s,*[round(row[k],9) for k in ['half','massRatio','boundFine','virial','fieldError']])
            if hi==80:profiles.extend(pr)
    for coarse,fine in zip(rows[:4],rows[4:]):
        assert all(abs(coarse[k]/fine[k]-1)<1e-4 for k in ['half','energy'])
    ref=np.genfromtxt(root.parent/'phase161'/'radial.csv',names=True,delimiter=',')[-1]
    assert abs(rows[4]['energy']-ref['I'])<1e-6 and abs(rows[4]['half']-ref['half'])<1e-6
    save('cores',rows);save('profiles',profiles)
