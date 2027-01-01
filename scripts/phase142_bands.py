"""Exploratory angular power spectrum, no fit or threshold."""
from pathlib import Path
import numpy as np
import sys
from phase142_test import Field, shapes, polygon, mesh, write


def bands(name,d,level):
    a = Field(name,d,6,None,False)
    z,f,_ = mesh(polygon(d)[0],level)
    u = z[f]
    v = np.roll(u,-1,axis=1)
    t = 1/(1-abs(u)**2)
    space = (2*u*t).sum(1)
    time = ((1+abs(u)**2)*t).sum(1)
    x = space/(time+np.sqrt(time*time-abs(space)**2))
    w = abs(2*np.angle(1-u.conj()*v).sum(axis=1))/(4*np.pi)
    n = 512
    phi = np.exp(2j*np.pi*np.arange(n)/n)
    for s in (1,2,3,4):
        obs = np.vstack([a.observe(y[:,None],phi,s)
                         for y in np.array_split(x,len(x)//32)]).reshape(len(x),n,4)
        spectrum = abs(np.fft.rfft(obs,axis=1)/n)**2
        spectrum[:,1:-1] *= 2
        power = np.einsum('i,ijk->jk',w,spectrum)/a.rms**2
        k = np.arange(1,n//2+1)
        q = np.tanh(s/2)**2
        target = np.r_[0,k*(1-q)**2*q**(k-1)]
        tail = q**(n//2)*(1+n//2*(1-q))
        err = abs(power-target[:,None]).sum(0)+tail
        print(name,level,s,'max L1',max(err),flush=True)
        for j in range(len(target)):
            yield [6,level,s,j,target[j],*power[j],tail]


if __name__ == '__main__':
    for name,d in shapes():
        if name in ('O','A+20','B-20'):
            rows = [r for l in (2,3,4) for r in bands(name,d,l)]
            write(Path(sys.argv[1]),name,'bands','space s k target h1 h2 h3 h4 tail',rows)
