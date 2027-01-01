"""Electric perturbations on the fixed Einstein backgrounds of Phase 169."""
from pathlib import Path
import sys
import numpy as np
from phase169 import static, parts, rhs, wave, base
from phase168_pole import solve
from phase178 import generator, orders, basis, outgoing, wr


def system(x,state,kappa,j):
    # State (X, x M/B), independent variable log x, frequency term separate.
    n,_,_,b,_ = parts(x,state,kappa)
    B = n*np.exp(state[3])
    a = generator(x,state[:2],j).astype(complex)
    a[:,2,1] *= x
    a[:,4,5] *= x
    a[:,3:,:3] *= (x*x/n)[:,None,None]
    a[:,3,0] += b
    a[:,4,1] += b+(1/n-1)*state[1]**2
    a[:,3:,3:] += (1-b)[:,None,None]*np.eye(3)
    if j==0:
        np.testing.assert_allclose(a[:,3,0],wave(x,state,kappa,False)[2],rtol=1e-8)
    return a,x/B


def product(g):
    while len(g)>1:
        g = g[1::2]@g[::2]
    return g[0]


def propagate(a,q,h,k):
    # Two Gauss nodes per step. Fourth-order Magnus and diagonal Pade.
    A = a.copy()
    A[:,3:,:3] -= (k*q)[:,None,None]**2*np.eye(3)
    A *= h[:,None,None]
    l,r = A[::2],A[1::2]
    m = (l+r)/2+np.sqrt(3)/12*(r@l-l@r)
    p = np.eye(6)+m@m/12
    return product(np.linalg.solve(p-m/2,p+m/2))


def prepare(sol,kappa,j,guess,fine=False):
    R,start,N,angle,size = (.84,.005,512,1.03,22) if fine else (.76,.01,256,.91,17)
    if j>=5:
        N *= 2
    def nodes(num):
        return ((np.arange(num)[:,None]+[.5-1/np.sqrt(12),.5+1/np.sqrt(12)])/num).ravel()
    y = np.log(start)+nodes(N)*np.log(R/start)
    a,q = system(np.exp(y),sol.sol(y),kappa,j)
    inside = a,q,np.full(len(y),np.log(R/start)/N)
    d = np.exp(1j*angle)
    length = size/guess.real
    field = solve(lambda t,u:d*rhs(R+d*t,u,kappa)/(R+d*t),(0,length),
                  sol.sol(np.log(R)),2e-11,True)
    t = length*(1-nodes(N//2))
    x = R+d*t
    a,q = system(x,field(t),kappa,j)
    h = -d*length/(N//2)/x
    outside = a,q,h
    phase = -sum(q*h)/2+sum(inside[1]*inside[2])/2
    end = R+d*length
    b = basis(j,-1)
    init = np.vstack([b,b*(orders(j)+1)])*start**(orders(j)+1)
    def det(k):
        u = propagate(*inside,k)@init
        g = outgoing(j,np.array([k]),end)[0]
        g[3:] *= end
        g = propagate(*outside,k)@g
        value = np.linalg.det(wr(g[None],u[None])[0])
        return value*np.exp(3j*k*phase)*(k/guess)**(3*j)
    return det


def locate(det,guess):
    k = guess
    for i in range(18):
        f = det(k)
        slope = (det(k+1e-6)-f)/1e-6
        delta = f/slope
        k -= delta
        if abs(delta)<2e-9:
            break
    if abs(delta)>1e-7 or k.real<=0 or k.imag>=0:
        raise RuntimeError((guess,k,delta))
    return k,abs(delta)


def flat():
    rows = np.genfromtxt(Path(__file__).resolve().parents[1]/'data/phase178/track.csv',
                         names=True,delimiter=',')
    return {int(r['j']):complex(r['omega'],-r['gamma']) for r in rows if np.isfinite(r['omega'])}


def run(out,js):
    out.mkdir(exist_ok=True,parents=True)
    seed = flat()
    prev = None
    history = {j:[] for j in js}
    for i in range(121):
        kappa = i/400
        prev = static(kappa,prev)
        scale = np.exp(prev.y[3,0])
        y = np.linspace(-8,5,4001)
        state = prev.sol(y)
        system(np.exp(y),state,kappa,0)
        optical = max(parts(np.exp(y),state,kappa)[3]+kappa*state[1]**2-2)
        for j in js:
            rows = history[j]
            guess = seed[j]
            if rows:
                guess = complex(*rows[-1][-2:])
            if len(rows)>1:
                guess += guess-complex(*rows[-2][-2:])
            guess = scale*guess
            k,err = locate(prepare(prev,kappa,j,guess),guess)
            if rows and abs(k-guess)>.12:
                raise RuntimeError(('check branch',j,kappa,k,guess))
            cycles = -k.real/(2*np.pi*k.imag)
            print(i,j,k,cycles,flush=True)
            rows.append([j,kappa,scale,optical,k.real,-k.imag,cycles,np.exp(-1/cycles),
                         err,k.real/scale,k.imag/scale])
            base.save(out,'order%d'%j,'j kappa center optical omega gamma cycles retained residual local_real local_imag',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),list(map(int,sys.argv[2:])))
