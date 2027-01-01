"""Sample unit-RMS directional inputs. Usage CACHE OUTPUT SHAPE ..."""
from pathlib import Path
import sys
import numpy as np
from phase142_test import Field, shapes, polygon, mesh

S = (0,.5,1,2,3,4)
CONTROLS = ('O','A+20','B-20')


def sites(d,level):
    z,f,_ = mesh(polygon(d)[0],level)
    u = z[f]
    t = 1/(1-abs(u)**2)
    space = (2*u*t).sum(1)
    time = ((1+abs(u)**2)*t).sum(1)
    x = space/(time+np.sqrt(time*time-abs(space)**2))
    w = abs(2*np.angle(1-u.conj()*np.roll(u,-1,axis=1)).sum(axis=1))/(4*np.pi)
    assert abs(sum(w)-1)<1e-10
    return x,w


def local(a):
    x = np.r_[0j,a.b[0]/(a.c[0]+1),a.z[[0,2]]/(1+np.sqrt(1-abs(a.z[[0,2]])**2))]
    v = np.exp(2j*np.pi*np.arange(1024)/1024)
    out,totals = [],[]
    for s in S:
        y = a.observe(x[:,None],v,s).reshape(4,len(v),-1)
        out.append([np.fft.rfft(y[:,::step],axis=1)[:,:9]*step/1024 for step in (4,2,1)])
        totals.append([np.einsum('iab,iac->ibc',y[:,::step],y[:,::step])*step/1024 for step in (4,2,1)])
    return np.array(out),np.array(totals)


def matrices(a,d,level,n):
    x,w = sites(d,level)
    g = a.sample(x)
    grids = (256,512,1024) if n==1024 else (256,)
    result = np.zeros((len(grids),len(S),10,7,7))
    v = np.exp(2j*np.pi*np.arange(n)/n)
    for t,s in enumerate(S):
        for start in range(0,len(x),32):
            sl = slice(start,start+32)
            y = a.observe(x[sl,None],v,s).reshape(32,n,7)
            for i,m in enumerate(grids):
                obs = y[:,::n//m]
                ft = np.fft.rfft(obs,axis=1)/m
                total = np.einsum('iab,iac,i->bc',obs,obs,w[sl],optimize=True)/m
                ft[:,1:-1] *= np.sqrt(2)
                check = np.einsum('iab,iac,i->bc',ft.conj(),ft,w[sl],optimize=True).real
                assert abs(total-check).max()<1e-12
                low = ft[:,:9]
                powers = np.einsum('iab,iac,i->abc',low.conj(),low,w[sl]).real
                result[i,t,:9] += powers
                result[i,t,9] += total-powers.sum(axis=0)
    return result,g,w


def run(cache,folder,name,d):
    extra = name in CONTROLS
    data = {}
    for dep in (5,6):
        a = Field(name,d,dep,cache,extra)
        a.grad[:,:4] /= a.rms
        if extra:
            a.grad[:,4:] /= np.sqrt(a.lam/(8*np.pi))
            x,w = sites(d,3)
            vec = a.sample(x)[:,4:]
            if dep==5:
                ref = vec
            else:
                cross = (vec.conj().T @ (w[:,None]*ref)).real/2
                if name=='O':
                    u,_,v = np.linalg.svd(cross)
                    rotation = u@v
                else:
                    rotation = np.diag(np.sign(cross.diagonal()))
                assert min(np.diag(rotation.T@cross))>.95
                a.grad[:,4:] = a.grad[:,4:]@rotation
            data['lam'+str(dep)] = a.lam
            for level,n in ([(3,256)] if dep==5 else [(3,1024),(4,256)]):
                mat,g,weights = matrices(a,d,level,n)
                key = str(dep)+str(level)
                data['m'+key], data['g'+key], data['w'+key] = mat,g,weights
        data['local'+str(dep)],data['total'+str(dep)] = local(a)
        print(name,dep,flush=True)
    np.savez(folder/(name+'.npz'),**data)


if __name__ == '__main__':
    cache,folder = map(Path,sys.argv[1:3])
    folder.mkdir(exist_ok=True,parents=True)
    for name,d in shapes():
        if name in sys.argv[3:] or 'all' in sys.argv[3:]:
            run(cache,folder,name,d)
