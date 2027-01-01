"""Track the open electric partial wave as a function of angular order."""
from pathlib import Path
import sys
import numpy as np
from scipy.signal import find_peaks
from scipy.special import hankel1e, gammaln
from phase177 import profile, base, grid, march, generator, wr
from phase177_poles import ray


def basis(j,sign):
    L = np.sqrt(j*(j+1))
    b = np.eye(3)
    b[:2,:2] = np.linalg.eigh([[L*L+2,-2*L*sign],[-2*L*sign,L*L]])[1]
    return b


def orders(j):
    return np.array([j-1,j+1,j])


def outgoing(j,k,x):
    l = orders(j)
    z = k[:,None]*x
    p = hankel1e(l+.5,z)*np.sqrt(np.pi*z/2)*np.exp(1j*np.pi*(l+1)/2)
    d = hankel1e(l-.5,z)*np.sqrt(np.pi*z/2)*np.exp(1j*np.pi*(l+1)/2)-l*p/z
    b = basis(j,1)
    # Common exp(ikx) omitted. Restore it in the Wronskian.
    return np.concatenate((b*p[:,None,:],b*(k[:,None]*d)[:,None,:]),axis=1)


def inside(sol,j,R,h,start,n):
    nodes = np.r_[np.geomspace(start,.5,n,endpoint=False),
                  np.linspace(.5,R,round((R-.5)/h)+1)]
    x = grid(nodes)
    a = generator(x,sol.sol(np.log(x)),j)
    b = basis(j,-1)
    powers = orders(j)+1
    y = np.vstack((b,b*powers/start))*start**powers
    return x,a,y


def initial(y,k):
    return np.tile(y.astype(k.dtype),(len(k),1,1))


def scan(sol,j):
    R = 8.
    k = np.linspace(1.,4*j,400*j-99)
    x,a,y = inside(sol,j,R,.075/k[-1],.01,220)
    u = march(x,a,k,initial(y,k))
    A = wr(outgoing(j,k,R),u)*np.exp(1j*k[:,None,None]*R)
    S = -A.conj()@np.linalg.inv(A)
    err = abs(S@S.conj().transpose(0,2,1)-np.eye(3)).max()
    delay = np.gradient(np.unwrap(np.angle(np.linalg.det(S))),k)
    peaks = find_peaks(delay,prominence=.05)[0]
    print(j,err,[(round(float(k[i]),3),round(float(delay[i]),4)) for i in peaks],flush=True)
    assert err<1e-4
    return [j,k[0],k[-1],err,len(peaks),k[delay.argmax()],delay.max()]


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(parents=True,exist_ok=True)
    sol = profile()
    base.save(out,'scan','j start end flux_error peaks k_max max_delay',[scan(sol,j) for j in range(2,9)])
