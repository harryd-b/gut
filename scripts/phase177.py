"""Polar partial waves on the Phase 161 unit winding."""
import sys
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
from phase168 import profile, base
from phase172 import charge


def generator(x,fv,j=2,control=''):
    f,v = fv
    s,c = np.sin(f),np.cos(f)
    q = base.charge(f) if np.iscomplexobj(f) else charge(f)
    p = base.qp(f)
    pp = -4*s*c/np.pi
    L = np.sqrt(j*(j+1))
    a = np.zeros((len(x),6,6),dtype=x.dtype)
    a[:,:3,3:] = np.eye(3)
    W = a[:,3:,:3]
    W[:,0,0] = (L*L+2*np.cos(2*f))/x**2+(q*pp+p*p)/x**4
    W[:,1,1] = (L*L-2*s*s-v*v)/x**2-2*q*s*c/(np.pi*x**4)
    W[:,0,1] = W[:,1,0] = -2*L*c/x**2+2*L*q*s/(np.pi*x**4)
    W[:,2,2] = L*L/x**2
    W[:,0,2] = W[:,2,0] = L*p/x**3
    a[:,4,5] = -2*s*v/(np.pi*x**2)
    a[:,2,1] = -a[:,4,5]
    if control:
        a[:,4,5] = a[:,2,1] = 0
        W[:] = np.diag([2.,12.,6.])/x[:,None,None]**2
        if control=='radial':
            W[:,0,0] = 2*np.cos(2*f)/x**2+(q*pp+p*p)/x**4
    return a


def basis(sign):
    d = np.array([[8,-2*np.sqrt(6)*sign],[-2*np.sqrt(6)*sign,6]])
    b = np.eye(3)
    b[:2,:2] = np.linalg.eigh(d)[1]
    return b


def march(x,a,k,Y):
    # RK4 on straight segments, coefficients sampled at half steps.
    k2 = k[:,None,None]**2
    def rhs(i,y):
        z = a[i]@y
        z[:,3:] -= k2*y[:,:3]
        return z
    for i in range(0,len(x)-2,2):
        h = x[i+2]-x[i]
        p = rhs(i,Y)
        q = rhs(i+1,Y+h/2*p)
        r = rhs(i+1,Y+h/2*q)
        t = rhs(i+2,Y+h*r)
        Y = Y+h/6*(p+2*q+2*r+t)
    return Y


def grid(nodes):
    x = np.empty(2*len(nodes)-1,dtype=nodes.dtype)
    x[::2] = nodes
    x[1::2] = (nodes[1:]+nodes[:-1])/2
    return x


def regular(sol,k,R,h,start,control=''):
    nodes = np.r_[np.geomspace(start,.5,round(2/h),endpoint=False),
                  np.linspace(.5,R,round((R-.5)/h)+1)]
    x = grid(nodes)
    a = generator(x,sol.sol(np.log(x)),control=control)
    b = np.eye(3) if control else basis(-1)
    # Leading regular logarithmic derivative on canonical momenta.
    y = np.vstack((b,b*np.array([2,4,3])/start))*start**np.array([2,4,3])
    return march(x,a,k,np.tile(y.astype(k.dtype),(len(k),1,1)))


def outgoing(k,x,control=''):
    z = k*x
    w = 1j/z
    p = np.stack([1+w,1+6*w+15*w*w+15*w**3,1+3*w+3*w*w],axis=1)
    d = -np.stack([w,6*w+30*w*w+45*w**3,3*w+6*w*w],axis=1)/x
    b = np.eye(3) if control else basis(1)
    return np.concatenate((b*p[:,None,:],b*(1j*k[:,None]*p+d)[:,None,:]),axis=1)*np.exp(1j*z)[:,None,None]


def wr(g,y):
    return g[:,:3].transpose(0,2,1)@y[:,3:] - g[:,3:].transpose(0,2,1)@y[:,:3]


def scattering(sol,k,R,h,start,control=''):
    a = wr(outgoing(k,R,control),regular(sol,k,R,h,start,control))
    return -a.conj()@np.linalg.inv(a)


def translation(sol):
    # Static shift, including Coulomb dipole. Differentiate on a log grid.
    y = np.linspace(-4,3,14001)
    x = np.exp(y)
    f,v = sol.sol(y)
    a = generator(x,(f,v),j=1)
    L = np.sqrt(2)
    q = charge(f)
    u = np.array([-v,-L*np.sin(f),L*q/x,
                  (v-np.sin(2*f)-q*base.qp(f)/x**2)/x,
                  -L*np.cos(f)*v/x,-L*q/x**2]).T
    dy = (u[:-4]-8*u[1:-3]+8*u[3:-1]-u[4:])/(12*(y[1]-y[0]))
    err = abs(dy-(x[:,None]*(a@u[:,:,None])[:,:,0])[2:-2]).max()
    print('translation',err,flush=True)
    assert err < 1e-6


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    translation(sol)
    for R,h,start,dk in [(16,.02,.012,.01),(28,.01,.006,.005)]:
        k = np.arange(round(.1/dk),round(4/dk)+1)*dk
        S = scattering(sol,k,R,h,start)
        free = scattering(sol,k[::10],R,h,start,'free')
        delay = np.gradient(np.unwrap(np.angle(np.linalg.det(S))),k)
        prob = abs(S[:,2,:2])**2
        peaks = find_peaks(delay,prominence=.05)[0]
        # Reference phase (-1)^(l+1) for outgoing waves normalized to exp(ikx).
        errors = (abs(S@S.conj().transpose(0,2,1)-np.eye(3)).max(),
              abs(S-S.transpose(0,2,1)).max(),abs(free-np.diag([1,1,-1])).max())
        print(R,'errors',*errors,
              'range',delay.min(),delay.max(),'peaks',list(zip(k[peaks],delay[peaks])),
              'conversion',prob.max(axis=0),flush=True)
        assert max(errors) < .001
        base.save(out,'scan%d'%R,'k delay orbital1_to_E2 orbital3_to_E2',
                  np.column_stack([k,delay,prob]))


if __name__=='__main__':
    run(Path(sys.argv[1]))
