"""Live radial leakage from real-frequency outgoing admittance."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp,quad,solve_bvp
from scipy.interpolate import CubicSpline
from phase169 import static, wave, base, parts,rhs


def advance(k,prev,fine):
    if k<=.410:
        return static(k,prev,fine)
    # Keep resolution around the minimum of N as the throat narrows.
    y = np.r_[np.linspace(prev.x[0],-.65,650,endpoint=False),
              np.linspace(-.65,-.25,2400,endpoint=False),
              np.linspace(-.25,prev.x[-1],601)]
    def bc(l,r):
        return [l[1]-l[0]+np.pi,l[2]-k*l[1]**2,r[1]+2*r[0],r[3]]
    sol = solve_bvp(lambda z,v:rhs(np.exp(z),v,k),bc,y,prev.sol(y),
                    tol=5e-9 if fine else 8e-8,max_nodes=45000)
    if not sol.success or np.max(sol.y[2])>=1 or np.max(sol.y[1])>=0:
        raise RuntimeError((k,sol.message))
    return sol


def leak(sol,k,guess,fine):
    r,extent,n,tol = (.48,150.,36001,2e-11) if fine else (.52,90.,18001,2e-10)
    scale = np.exp(sol.y[3,0])
    y0,y1 = sol.x[[0,-1]]
    y = np.r_[np.linspace(y0,-1,n//2,endpoint=False),
              np.linspace(-1,-.5,n//2,endpoint=False),np.linspace(-.5,-.36,n,endpoint=False),
              np.linspace(-.36,0,n//2,endpoint=False),np.linspace(0,y1,n//2)]
    x = np.exp(y)
    B,_,D = wave(x,sol.sol(y),k)
    # At the outer mesh endpoint continue the leading electrovac tail.
    R = x[-1]
    m = (1-B[-1])*R+k/R
    s = CubicSpline(y,np.column_stack([scale*x/B,B*D/(scale*x)]))
    def eq(t):
        if t<=y1:
            return s(t)
        x = np.exp(t)
        B = 1-m/x+k/x**2
        return scale*x/B,(2+(m/x-2*k/x**2))/(scale*x)
    boundary = np.log(extent/(guess*scale))
    def calc(u):
        def ode(t,v):
            a,b = eq(t)
            p = b-u*u*a
            return [v[1]*a,p*v[0],v[3]*a,p*v[2]-2*u*a*v[0]]
        def prop(t,init):
            res = solve_ivp(ode,[t,np.log(r)],init,method='DOP853',atol=tol*1e-3,rtol=tol)
            assert res.success
            return res.y[:,-1]
        a,b,au,bu = prop(y0,[1.,2/s(y0)[0],0.,0.])
        z = extent*u/guess
        c,d,cu,du = prop(boundary,[1+1j/z, u*(1j-1/z-1j/z**2),-1j/(z*u),1j+1j/z**2])
        F = b/a-(d/c).real
        slope = (bu-b*au/a)/a-((du-d*cu/c)/c).real
        return F,u/abs(c)**2,abs(c),slope
    u = guess
    for _ in range(14):
        err,loss,amp,slope = calc(u)
        if abs(err/slope)<1e-11:
            break
        u -= err/slope
    stability = abs((calc(u+.00002)[0]-calc(u-.00002)[0])/(.00004*slope)-1)
    gamma = -scale*loss/slope
    assert gamma>0 and abs(u-guess)<.05 and abs(err)<1e-6 and stability<1e-4,(u,err,gamma,stability)
    return [k,scale,min(1-sol.y[2]),u*scale,gamma,u*scale/(2*np.pi*gamma),
            u,amp,slope,err,stability,m/(2*k)]


def optics(sol,k):
    def data(x):
        state = sol.sol(np.log(x))
        n,_,_,b,_ = parts(x,state,k)
        A = np.exp(state[3])
        return A*n,A*A*n/x**2,b+k*state[1]**2-2
    x = np.geomspace(.1,6,5000)
    idx = np.flatnonzero(np.diff(np.sign(data(x)[2])))
    assert len(idx)==2
    low,high = [brentq(lambda r:data(r)[2],x[i],x[i+1]) for i in idx]
    v = data(low)[1]
    end = brentq(lambda r:data(r)[1]-v,high,1e4)
    def integrand(r):
        B,V,_ = data(r)
        return np.sqrt(max(0.,V-v))/B
    action = quad(integrand,low,end,points=[high],limit=400,epsrel=1e-7)[0]
    return [k,low,high,np.sqrt(v),np.sqrt(data(high)[1]),end,action]


def run(out,fine):
    out.mkdir(exist_ok=True,parents=True)
    tag = 'fine' if fine else 'coarse'
    sol = None
    rows,barriers = [],[]
    guess = 1.83
    steps = [i/1000 for i in list(range(0,401,25))+list(range(401,411))]
    steps += [i/10000 for i in range(4102,4171,2)]
    steps += [i/100000 for i in range(41705,41781,5)]
    for k in steps:
        sol = advance(k,sol,fine)
        if k in [.3,.35,.375,.4,.41,.413,.415,.416,.417,.4178]:
            barriers.append(optics(sol,k))
            base.save(out,'barrier_'+tag,'kappa minimum maximum floor peak exit action',barriers)
        if k in [.375,.4,.405,.41,.413,.415,.416,.417,.4178]:
            row = leak(sol,k,guess,fine)
            guess = row[6]
            rows.append(row)
            print(tag,*row[:7],flush=True)
            base.save(out,'live_'+tag,'kappa center min_N omega gamma cycles local outgoing_abs slope residual derivative_change mass',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2]=='fine')
