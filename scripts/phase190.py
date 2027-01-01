"""Neutral wave map, core kinematics and nonlinear sine-Gordon control."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from phase161 import save


def neutral(out):
    rows = []
    for s in (1.,.5,.25,.125,.0625):
        r = s*np.linspace(.0001,1,10001)
        d = s*s+r*r
        F = np.pi-2*np.arctan(r/s)
        Fr, Ft = -2*s/d,-2*r/d
        Frr, Ftt = 4*s*r/d**2,-4*s*r/d**2
        residual = r*r*(Ftt-Frr)-2*r*Fr+np.sin(2*F)
        energy = simpson(r*r*(Ft*Ft+Fr*Fr)+2*np.sin(F)**2,x=r)
        # Integral of 4 d[u^3/(1+u^2)] from u=0 to u=1.
        assert abs(energy/s-2)<1e-8 and max(abs(residual))<1e-12
        rows.append([s,2/s,energy,max(abs(residual))])
    save(out,'collapse','remaining central_gradient cone_energy residual',rows)
    # In a local target chart u=(U1,U2,U3), u=0 locates the antipode.
    # Initial Jacobian bI and a circular perturbation vanishing at x=0.
    rows = []
    b,k,w = 2.,1.5,1.5
    for eps in (.02,.04,.08):
        for drift in (-.3,0.,.3):
            jac = b*np.eye(3)
            jac[1,2] += eps*k
            ut = np.array([0.,-eps*w,-b*drift])
            v = np.linalg.solve(jac,-ut)
            assert np.linalg.norm(jac@v+ut)<1e-12 and abs(v[2]-drift)<1e-12
            rows.append([eps,k,w,drift,*v])
    save(out,'centre','amplitude k omega drift vx vy vz',rows)


def packet(x,h,width,carrier):
    # Apply (-d/dx+tanh x) to an exact positive-frequency free packet.
    k = 2*np.pi*np.fft.fftfreq(len(x),h)
    w = np.hypot(1,k)
    z = x+20
    f = np.fft.fft(np.exp(-.5*(z/width)**2+1j*carrier*z))/(-1-1j*k)
    def lift(a):
        return (np.tanh(x)*np.fft.ifft(a)-np.fft.ifft(1j*k*a)).real
    def linear(t):
        # Linear shift of the pi crossing: -eta(0,t)/2.
        return .5*np.real(np.sum(1j*k*f*np.exp(-1j*w*t)*(-1.)**np.arange(len(x))))/len(x)
    return lift(f), lift(-1j*w*f), linear


def simulate(h,eps,kind,width=4.,carrier=1.5):
    dt = .4*h
    x = h*np.arange(-round(96/h),round(96/h))
    K = 4*np.arctan(np.exp(x))
    zero = 2/np.cosh(x)
    f,g,linear = packet(x,h,width,carrier)
    if kind=='width':
        q,p = 4*np.arctan(np.exp(x/1.1)),np.zeros_like(x)
    else:
        if kind=='left':
            ix = (-np.arange(len(x)))%len(x)
            f,g = -f[ix],-g[ix]
        q,p = K+eps*f,eps*g
    q[:2],q[-2:] = 0,2*np.pi
    p[:2],p[-2:] = 0,0
    def lap(u):
        a = np.zeros_like(u)
        a[2:-2] = (16*(u[1:-3]+u[3:-1])-u[:-4]-u[4:]-30*u[2:-2])/(12*h*h)
        return a
    def acc(u):
        a = lap(u)-np.sin(u)
        a[:2],a[-2:] = 0,0
        return a
    def energy(u,v):
        return h*(np.sum(v*v/2+2*np.sin(u/2)**2)-np.dot(u,lap(u))/2)
    E = energy(q,p)
    rows = []
    for n in range(round(56/dt)+1):
        if n%round(.32/dt)==0:
            t = n*dt
            near = abs(x)<1.
            level = brentq(CubicSpline(x[near],q[near]-np.pi),-.8,.8)
            # Fit translation by exact projection of the translated reference.
            proj = brentq(lambda a: np.dot(q-4*np.arctan(np.exp(x-a)),zero),-.8,.8)
            prediction = eps*linear(t)*(-1 if kind=='left' else 1)
            outside = abs(x)>10
            density = .5*(p*p+np.gradient(q,h,edge_order=2)**2)+2*np.sin(q/2)**2
            exterior = h*density[outside].sum()
            winding = (q[-1]-q[0])/(2*np.pi)
            rows.append([t,level,proj,prediction,energy(q,p)/E-1,winding,exterior])
        if n==round(56/dt):
            break
        a = acc(q)
        b = acc(q+.5*dt*p)
        c = acc(q+.5*dt*(p+.5*dt*a))
        d = acc(q+dt*(p+.5*dt*b))
        q,p = q+dt*p+dt*dt*(a+b+c)/6,p+dt*(a+2*b+2*c+d)/6
    r = np.array(rows)
    assert np.max(abs(r[:,4]))<1e-5 and np.all(r[:,5]==1)
    assert abs(r[-1,1]-r[-1,2])<1e-3
    summary = [E,np.max(abs(r[:,4])),np.max(abs(r[:,1])),np.max(abs(r[:,2])),
               np.max(abs(r[:,1]-r[:,3])),*r[-1,1:3],r[0,6],r[-1,6]]
    return summary,rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    neutral(out)
    results,curves = [],[]
    cases = [(.08,eps,'right') for eps in (0.,.01,.02,.04,.08,-.08)]
    cases += [(.08,.08,'left'),(.04,.08,'right'),(.08,0.,'width'),(.04,0.,'width')]
    for args in cases:
        summary,rows = simulate(*args)
        results.append([*args,*summary])
        curves.extend([*args,*r] for r in rows)
        print(*args,summary[2],summary[5],summary[6],flush=True)
    assert abs(results[4][8]-results[7][8])<1e-3
    assert abs(results[4][8]+results[6][8])<1e-8
    save(out,'summary','h eps case energy drift peak_level peak_projection linear_error final_level final_projection outside_initial outside_final',results)
    save(out,'motion','h eps case t level projection linear_level drift winding outside',curves)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
