"""Direct ray propagation. Argument is the solver cache directory."""
import csv
import sys
from pathlib import Path

import numpy as np
from matplotlib.tri import Triangulation
from scipy.integrate import solve_ivp
from phase141_solve import system, polygon, shapes


def klein(z):
    return 2*z/(1+abs(z)**2)


def radial(lam, times):
    h = 1e-6
    solution = solve_ivp(lambda s,y: [y[1],-lam*y[0]-y[1]/np.tanh(s)],
                         (h,times[-1]),[1-lam*h*h/4,-lam*h/2],t_eval=times[1:],
                         method="DOP853",rtol=1e-12,atol=1e-14)
    assert solution.success
    return np.r_[1,solution.y[0]]


def fold(p, c, b):
    p = p.copy()
    active = np.arange(len(p))
    for _ in range(40):
        x = p[active]
        violation = (klein(x)[:,None]*b.conj()).real*c-abs(b)**2
        side = violation.argmax(1)
        mask = violation.max(1)>1e-12
        if not mask.any():
            return p
        active = active[mask]
        j = side[mask]
        y = x[mask]
        p[active] = (c[j]*y-b[j])/(c[j]-b[j].conj()*y)
    raise RuntimeError("ray folding did not terminate")


def measure(folder, name, d, depth):
    _,M,_,z,f,ids,_ = system(d,depth)
    _,(c,_,b,_) = polygon(d)
    cache = np.load(folder/(name+str(depth)+'.npz'))
    fields = np.column_stack((np.ones(M.shape[0]),cache['vec'][:,:3]))
    rms = np.sqrt((fields*(M@fields)).sum(0)/M.sum())
    q = klein(z)
    tri = Triangulation(q.real,q.imag,f)
    locate = tri.get_trifinder()

    def sample(p):
        x = klein(p)
        j = locate(x.real,x.imag)
        # Roundoff exactly on an outer edge.
        if min(j)<0:
            t = x[j<0]*(1-1e-11)
            j[j<0] = locate(t.real,t.imag)
        assert min(j)>=0
        face = f[j]
        a,e,g = q[face].T
        l,r = e-a,g-a
        denom = (l.conj()*r).imag
        v = ((x-a).conj()*r).imag/denom
        w = (l.conj()*(x-a)).imag/denom
        return np.einsum('ij,ijk->ik',np.column_stack((1-v-w,v,w)),fields[ids[face]])

    # Test non-nodal points along all eight sides.
    mid = b/(c+1)
    t = np.linspace(-.97,.97,51)
    side = (klein(z[:8])[:,None]*(1-t)+klein(np.roll(z[:8],-1))[:,None]*(1+t))/2
    side /= 1+np.sqrt(1-abs(side)**2)
    other = (c[:,None]*side-b[:,None])/(c[:,None]-b[:,None].conj()*side)
    seam = abs(sample(side.ravel())-sample(other.ravel())).max()
    assert seam<1e-8, seam
    x = np.r_[0j,mid[0],z[[0,2]]/(1+np.sqrt(1-abs(z[[0,2]])**2))]
    s = np.arange(17)/4
    expected = np.array([radial(l,s) for l in np.r_[0,cache['val'][1:4]]]).T
    reference = sample(x)[:,None,:]*expected
    for n in (1024,2048,4096,8192):
        u = np.tanh(s[:,None]/2)*np.exp(2j*np.pi*np.arange(n)/n)
        p = (x[:,None,None]+u)/(1+x[:,None,None].conj()*u)
        obs = sample(fold(p.ravel(),c,b)).reshape(len(x),len(s),n,4)
        assert abs(obs[:,:,:,0]-1).max()<1e-10

        def error(delta):
            return np.linalg.norm(delta[:,:,1:],axis=2)/np.linalg.norm(rms[1:])

        previous = None
        rows = []
        for count in (n//4,n//2,n):
            mean = obs[:,:,::n//count,:].mean(axis=2)
            err = error(mean-reference)
            diff = error(mean-previous) if previous is not None else np.zeros_like(err)
            rows.append([name,depth,count,err.max(),diff.max(),seam])
            previous = mean
        print(rows[-1],flush=True)
        yield from rows
        if diff.max()<.002:
            break
    assert err.max()<.01 and diff.max()<.002


if __name__ == '__main__':
    with open('data/phase141_signal.csv','w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(['shape','depth','angles','peak_error','change_from_previous_or_zero','seam'])
        for name,d in shapes():
            if name in ('O','A+20','B-20'):
                for depth in (5,6):
                    writer.writerows(measure(Path(sys.argv[1]),name,d,depth))
