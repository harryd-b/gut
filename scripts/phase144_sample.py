"""Direct and half-distance correlation matrices and scalar endpoint data."""
from pathlib import Path
import sys
import numpy as np
from phase143_sample import Field,sites,shapes,S
from phase142_field import ray
from phase141_signal import klein
from phase126_fem import mesh
from phase126_shapes import polygon


def scalar(a,p):
    x = klein(p)
    k = a.locate(x.real,x.imag)
    if min(k)<0:
        t = x[k<0]*(1-1e-10)
        k[k<0] = a.locate(t.real,t.imag)
    assert min(k)>=0
    face = a.f[k]
    q,e,g = a.q[face].T
    l,r = e-q,g-q
    det = (l.conj()*r).imag
    v = ((x-q).conj()*r).imag/det
    w = (l.conj()*(x-q)).imag/det
    weights = np.column_stack((1-v-w,v,w))*a.gamma_inv[face]
    weights /= weights.sum(1)[:,None]
    return np.einsum('ij,ijk->ik',weights,a.potential[face])


def setup(cache,name,d,depth):
    a = Field(name,d,depth,cache,True)
    a.grad[:,:4] /= a.rms
    scale = np.sqrt(a.lam/(8*np.pi))
    a.grad[:,4:] /= scale
    edge = mesh(polygon(d)[0],depth)[2]
    eq = np.arange(len(a.z))
    eq[:8] = 0
    for j in range(4):
        eq[edge[j,1:]] = edge[j+4,:0:-1]
    ids = np.unique(eq,return_inverse=True)[1]
    with np.load(cache/(name+str(depth)+'.npz')) as file:
        a.potential = file['vec'][ids,:3]/scale
    return a


def sample(a,d,level,n):
    x,w = sites(d,level)
    grids = [256,512] if n==512 else [256]
    out = np.zeros((len(grids),len(S),3,7,7))
    phi = np.exp(2j*np.pi*np.arange(n)/n)
    for start in range(0,len(x),32):
        sl = slice(start,start+32)
        y = x[sl,None]
        base = scalar(a,x[sl])[:,None,:]
        initial = (a.sample(x[sl])[:,None,:]*phi.conj()[None,:,None]).real
        for distance in sorted(set(S)|{s/2 for s in S}):
            p,u = ray(y,phi,distance)
            p,u = a.fold(p.ravel(),u.ravel())
            obs = (a.sample(p)*u.conj()[:,None]).real.reshape(len(y),n,7)
            if distance in S:
                diff = scalar(a,p).reshape(len(y),n,3)-base
            for i,m in enumerate(grids):
                step = n//m
                weight = w[sl]/m
                z = obs[:,::step]
                if distance in S:
                    mat = out[i,S.index(distance)]
                    mat[0] += np.einsum('i,ijk,ijl->kl',weight,initial[:,::step],z,optimize=True)
                    delta = diff[:,::step]
                    mat[2,4:,4:] += np.einsum('i,ijk,ijl->kl',weight,delta,delta,optimize=True)
                if 2*distance in S:
                    ft = np.fft.rfft(z,axis=1)/m
                    k = np.arange(m//2+1)
                    sign = (-1.)**(k+1)
                    sign[1:-1] *= 2
                    # Reframing by an arbitrary angle cancels in each product.
                    if start==0:
                        shifted = ft*np.exp(.37j*k)[None,:,None]
                        assert abs(abs(shifted)-abs(ft)).max()<1e-12
                    out[i,S.index(2*distance),1] += np.einsum(
                        'i,j,ijk,ijl->kl',w[sl],sign,ft.conj(),ft,optimize=True).real
    return (out+out.swapaxes(-1,-2))/2


def run(cache,folder,name,d,refine):
    dest = folder/(name+'.npz')
    data = {}
    if refine:
        with np.load(dest) as old:
            data.update(old)
    for depth in ([7] if refine else [5,6]):
        a = setup(cache,name,d,depth)
        key = str(depth)
        data['lam'+key] = a.lam
        for level in ([3,4] if depth>=6 else [3]):
            n = 512 if depth>=6 and level==3 else 256
            data[key+str(level)] = sample(a,d,level,n)
            print(name,depth,level,a.lam,flush=True)
    np.savez(dest,**data)


if __name__ == '__main__':
    cache,folder = map(Path,sys.argv[1:3])
    folder.mkdir(exist_ok=True,parents=True)
    for name,d in shapes():
        if name in sys.argv[3:]:
            run(cache,folder,name,d,'--refine' in sys.argv)
