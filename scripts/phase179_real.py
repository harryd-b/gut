"""Real-axis cross-check with direct RK4 in log radius, no complex ray."""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import find_peaks
from scipy.integrate import simpson
from phase179 import static, system, basis, orders, base, outgoing, wr


def scan(sol,j,w,g,refined):
    R = 1.05
    end = (160 if refined else 100)/w
    start = .004 if refined else .008
    size = 2 if refined else 1
    k = w+g*np.linspace(-2,2,81) if refined else (
        np.linspace(.70,1.04,681) if j==2 else np.linspace(3.55,4.25,2801))
    def march(left,right,n,Y):
        y = np.linspace(np.log(left),np.log(right),2*n+1)
        x = np.exp(y)
        a,q = system(x,sol.sol(y),.3,j)
        a = a.real.copy()
        h = 2*(y[1]-y[0])
        k2 = k[:,None,None]**2
        def deriv(i,U):
            p = a[i]@U
            p[:,3:] -= q[i]**2*k2*U[:,:3]
            return p
        for i in range(0,2*n,2):
            p = deriv(i,Y)
            t = deriv(i+1,Y+h*p/2)
            s = deriv(i+1,Y+h*t/2)
            r = deriv(i+2,Y+h*s)
            Y = Y+h/6*(p+2*t+2*s+r)
        return Y,simpson(q,x=y)
    b = basis(j,-1)
    u,z1 = march(start,R,1200*size,np.tile(np.vstack([b,b*(orders(j)+1)]),(len(k),1,1)))
    G = outgoing(j,k,end)
    G[:,3:] *= end
    # Real ODE with the real and imaginary exterior columns packed side by side.
    gmat,z2 = march(end,R,2400*size,np.concatenate([G.real,G.imag],axis=2))
    A = wr(gmat[:,:,:3]+1j*gmat[:,:,3:],u)
    phase = np.unwrap(-2*np.angle(np.linalg.det(A)))
    delay = np.gradient(phase,k)-6*(z1-z2)
    peaks = find_peaks(delay,prominence=10)[0]
    print(j,refined,'reference',w,g,'peaks',[(k[i],delay[i],delay[i]*g/2) for i in peaks],flush=True)
    if refined:
        assert abs(k[delay.argmax()]-w)<.15*g
        assert abs(delay.max()*g/2-1)<.15
    return [[j,int(refined),k[i],delay[i],delay[i]*g/2] for i in peaks]


def run(out):
    sol = None
    for i in range(25):
        sol = static(i/80,sol,True)
    a = np.loadtxt(out/'checks.csv',delimiter=',',skiprows=1)
    rows = []
    for j in [2,8]:
        w,g = a[(a[:,0]==j)&(a[:,1]==.3)][0,2:4]
        for fine in [True,False]:
            rows.extend(scan(sol,j,w,g,fine))
    base.save(out,'real','j refined frequency delay relative_height',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
