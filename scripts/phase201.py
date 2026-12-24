"""Angular completions of the Phase 200 Gaussian response."""
from pathlib import Path
import sys
import numpy as np
from phase168 import profile,base
from phase201_basis import Box,rotation,low,harmonic,wt,mu,sn,kernel

cuts = np.array([.5,1.,2.,4.,8.])


def direct(o,j,modes,axial=False,probes=None):
    x,S,C,h,p,rho = o.x,o.S,o.C,o.h,o.p,o.rho
    Y,B = harmonic(j)
    L = np.sqrt(j*(j+1))
    aa,bb,ab = wt@(sn**2*Y**2),wt@(sn**2*B**2),wt@(sn*mu*Y*B)
    if axial:
        w,t = modes
        ir = (x*x*(1-S*S*bb))@(t*t)
        radial = (p*C/(2*S)*bb)[:,None]*t**2
        angular = (-rho*(1-bb)/S**2)[:,None]*t**2
    else:
        w,a,b = modes
        ir = (x*x*(C*C-S*S)*aa)@(a*a)+(x*x*(1-bb-S*S*bb))@(b*b)
        ir += (2*x*x*C*ab)@(a*b)
        radial = (-2*S*C/np.pi*aa)[:,None]*a**2+(p*C/(2*S)*bb)[:,None]*b**2
        # Integrate derivative of p*a against test*(b/S) by parts.
        # The product derivative of b/S also contributes to radial flux.
        v = b/S[:,None]
        u = p[:,None]*a
        radial -= L*aa*u*v
        dv = (np.vstack([v[1:],np.zeros_like(v[:1])])-np.vstack([np.zeros_like(v[:1]),v[:-1]]))/(2*h)
        # The off-diagonal Jacobian -F_theta theta_x contributes -L*bb*u*dv.
        angular = L*(aa-bb)*u*dv+(rho/S**2)[:,None]*(2*C[:,None]*ab*a*b-(1-bb)*b*b)
        for k in (j-1,j+1):
            if k<1: continue
            alpha = rotation(j,k)[0]
            G,D = kernel(x,k)
            y = -L*rho[:,None]*v
            # Integral of (u'+y) G (u'+y), including contact part.
            ir += alpha**2*((u*u).sum(axis=0)+h*(
                 (y*(G@y)).sum(axis=0)-2*(u*(D@y)).sum(axis=0)
                 -k*(k+1)*(u*((G/np.outer(x,x))@u)).sum(axis=0)))
    dm = h*((x*x)@angular-2*x@radial)
    di = h*(ir+2*o.A@angular-2*o.Ax@radial)
    if probes is not None:
        return di,[h*(g@angular-dg@radial) for g,dg in probes]
    return np.exp(-2*(w[None,:]/cuts[:,None])**2)/(2*w)@np.array([di,dm]).T


def pair(o,j,k,polar,axial,probes=None):
    w,a,b = polar
    nu,z = axial
    x,h,S,C,rho = o.x,o.h,o.S,o.C,o.rho
    alpha,beta = rotation(j,k)
    G,D = kernel(x,k)
    L = np.sqrt(j*(j+1))
    u = o.p[:,None]*a
    v = (rho/S)[:,None]*b
    # Transport of a test function times sin(theta)^2 on a charge shell.
    def move(t,dt):
        return -alpha*dt[:,None]*u-2*beta*t[:,None]*v
    T = 2*(x*x)[:,None]*(alpha*C[:,None]*a+beta*b)
    T += move(o.A,o.Ax)/S[:,None]
    T -= h*alpha*(rho/S)[:,None]*(D.T@u+L*(G@v))
    T = h*T.T@z
    if probes is not None:
        return T,[h*move(g,dg).T@(z/S[:,None]) for g,dg in probes]
    Q = h*move(x*x,2*x).T@(z/S[:,None])
    den = 2*(w[:,None]+nu)
    return np.array([[np.exp(-(w/c)**2)@v0@np.exp(-(nu/c)**2)
                     for v0 in (T*T/den,T*Q/den)] for c in cuts])


def calculate(sol,R,h):
    o = Box(sol,R,h)
    rows = []
    axial = {k:o.axial(k) for k in (1,3)}
    pol = {0:o.polar(0)}
    def block(j,klist,top):
        q = o.polar(j,top) if j else pol[0]
        return direct(o,j,q)-sum(pair(o,j,k,q,axial[k]) for k in klist)
    first = direct(o,1,axial[1],True)+block(0,[1],False)
    small = first+block(2,[1],True)
    large = first+direct(o,3,axial[3],True)+block(2,[1,3],False)+block(4,[3],True)
    old = np.genfromtxt(Path(__file__).resolve().parents[1]/'data/phase200/matched.csv',
                       names=True,delimiter=',')
    for level,total in [(0,first),(1,small),(3,large)]:
        for c,(di,dm) in zip(cuts,total):
            row = old[(old['R']==R)&(old['h']==h)&(old['cutoff']==c)]
            if not level and len(row):
                np.testing.assert_allclose([di,dm],[row[0]['directI']-row[0]['pairI'],row[0]['connectedM']],rtol=1e-6,atol=1e-8)
            value = dm/o.I-o.m*di/o.I**2
            rows.append([R,h,level,c,di,dm,value])
    return rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows = []
    for R,h in [(8,.05),(16,.1),(16,.05),(32,.1),(32,.05),(64,.1),(16,.025),(32,.025),(64,.05)]:
        block = calculate(sol,R,h)
        rows.extend(block)
        print(R,h,np.round([r[-1] for r in block[5:]],5),flush=True)
    base.save(out,'response','radius h max_orbital cutoff inertia dipole correction',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
