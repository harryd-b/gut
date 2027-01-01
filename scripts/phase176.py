"""Regular coupled waves and unit-flux scattering in the axial dipole."""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import find_peaks
from scipy.integrate import simpson, cumulative_simpson
from phase168 import profile, base


def potentials(x, fv, radial=False):
    f, v = fv
    s = np.sin(f)
    if radial:
        return (-4*s*s/x**2+(base.qp(f)**2-2*base.charge(f)*np.sin(2*f)/np.pi)/x**4,0*x)
    b = -2*s*v/(np.pi*x*x)
    delta = (-2*s*s-v*v)/x**2 - np.sin(2*f)*base.charge(f)/(np.pi*x**4)
    return delta,b


def march(x, k, coeff, u, v):
    # Matrix Numerov using Y=(1-step^2 Q/12)U, U''=QU.
    h = x[1]-x[0]
    a = h*h/12
    delta,b = coeff
    d = 1+a*k*k
    def start(j, value):
        r = d-2*a/x[j]**2
        m = a*k*b[j]
        return np.stack(((r-a*delta[j])*value[:,0]+m*value[:,1],
                         r*value[:,1]+m*value[:,0]),axis=1)
    old,now = start(0,u),start(1,v)
    last = []
    for j in range(2,len(x)):
        nxt = 12*v-10*now-old
        r = d-2*a/x[j]**2
        l = r-a*delta[j]
        m = a*k*b[j]
        v = np.stack((r*nxt[:,0]-m*nxt[:,1],l*nxt[:,1]-m*nxt[:,0]),axis=1)/(l*r-m*m)[:,None,:]
        old,now = now,nxt
        if j >= len(x)-5:
            last.append(v)
    return last[-1], sum(a*u for a,u in zip([3,-16,36,-48,25],last))/(12*h)


def regular(sol, k, radius, h, free=False, radial=False):
    x = np.linspace(h,radius,round(radius/h))
    delta,b = potentials(x,sol.sol(np.log(x)),radial)
    if free:
        delta,b = 0*delta,0*b
    q = -k[:,None,None]**2*np.eye(2)
    q[:,0,0] += delta[0]
    q[:,0,1] = q[:,1,0] = -k*b[0]
    def origin(z):
        return z*z*(np.eye(2)+z*z*q/10)
    return march(x,k[:,None],(delta,b),origin(h),origin(2*h))


def scatter(sol,k,r,h,free=False):
    u,v = regular(sol,k,r,h,free)
    wave = np.exp(1j*k*r)*(1+1j/(k*r))
    slope = 1j*k*wave-1j*np.exp(1j*k*r)/(k*r*r)
    incoming = slope[:,None,None]*u-wave[:,None,None]*v
    S = -incoming.conj()@np.linalg.inv(incoming)
    error = np.max(abs(S@S.conj().transpose(0,2,1)-np.eye(2)))
    symmetry = np.max(abs(S[:,0,1]-S[:,1,0]))
    delay = np.gradient(np.unwrap(np.angle(np.linalg.det(S))),k,edge_order=2)
    prob = abs(S[:,1,0])**2
    return S,delay,prob,error,symmetry


def inertia(sol):
    y = np.linspace(-12,10,30001)
    x = np.exp(y)
    f,v = sol.sol(y)
    H = x*np.sin(f)
    source = potentials(x,(f,v))[1]*H
    # Inverse of free magnetic operator with regular/decaying boundaries.
    low = cumulative_simpson(x**3*source,x=y,initial=0)
    high = cumulative_simpson(source[::-1],x=-y[::-1],initial=0)[::-1]
    field = (low/x+x*x*high)/3
    K = simpson(x*H**2,x=y)+x[-1]*H[-1]**2
    EM = simpson(x*field*source,x=y)
    print('inertia',K,EM,K+EM)


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    sol = profile()
    inertia(sol)
    for r,h,dk in [(12,.005,.01),(24,.0025,.005)]:
        k = np.arange(round(.02/dk),round(8/dk)+1)*dk
        S,delay,prob,error,sym = scatter(sol,k,r,h)
        free = scatter(sol,k[::10],r,h,True)[0]
        control = np.max(abs(free-np.eye(2)))
        peaks = find_peaks(delay,prominence=.05)[0]
        print(r,error,sym,control,'conversion',k[prob.argmax()],prob.max(),
              'delay peaks',list(zip(k[peaks],delay[peaks])),'range',delay.min(),delay.max(),flush=True)
        assert max(error,sym,control) < 1e-4
        base.save(out,'scan%d'%r,'k trace_delay conversion',
                  np.column_stack([k,delay,prob]))


if __name__ == '__main__':
    run(Path(sys.argv[1]))
