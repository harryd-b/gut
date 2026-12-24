"""Instantaneous sigma stress in overlapping Phase 161 profiles."""
from pathlib import Path
import sys
import numpy as np
from phase207 import rule, cases, save
from phase168 import profile


def mul(a,b):
    c,d = a[...,:1],b[...,:1]
    u,v = a[...,1:],b[...,1:]
    return np.concatenate([c*d-(u*v).sum(axis=-1,keepdims=True),
                           c*v+d*u+np.cross(u,v)],axis=-1)


def sample(sol,sep,n):
    u,w = rule(n)
    phi = 2*np.pi*np.arange(n//2)/(n//2)
    t = np.sqrt(1-u*u)
    direction = np.stack([np.outer(t,np.cos(phi)),np.outer(t,np.sin(phi)),
                          u[:,None]*np.ones_like(phi)],axis=-1).reshape(-1,3)
    r = np.repeat(sep/(2*u),len(phi))
    weight = np.repeat((sep/2)**2*w/(2*u**3*len(phi)),len(phi))
    F,V = sol.sol(np.log(np.minimum(500.,r)))
    outer = r>500
    F[outer] *= (500/r[outer])**2
    V[outer] = -2*F[outer]
    def maps(M,side):
        a = direction*[1,1,side]
        d = a@M.T
        S,C = np.sin(F),np.cos(F)
        U = np.column_stack((C,S[:,None]*d))
        dr = (V*C-S)[:,None,None]*a[:,:,None]*d[:,None,:]
        grad = np.concatenate([(-S*V)[:,None,None]*a[:,:,None],
                               dr+S[:,None,None]*M.T],axis=-1)/r[:,None,None]
        return U,grad
    return maps,weight


def stress(g):
    return .5*((g[:,2,:]**2).sum(axis=1)-(g[:,:2,:]**2).sum(axis=(1,2)))


def measure(maps,weight,A,B):
    a,da = maps(A,1)
    b,db = maps(B,-1)
    free = stress(da)+stress(db)
    # Normalized sum and quaternion product agree to linear order near vacuum.
    c = a+b-[1,0,0,0]
    norm = np.linalg.norm(c,axis=1,keepdims=True)
    assert min(norm[:,0])>.9
    c = (c/norm)[:,None,:]
    d = da+db
    dsum = (d-c*(c*d).sum(axis=-1,keepdims=True))/norm[:,None,:]
    dprod = mul(da,b[:,None,:])+mul(a[:,None,:],db)
    return weight@(stress(dsum)-free),weight@(stress(dprod)-free)


def run(out):
    sol = profile()
    C = sol.sol(np.log(500.))[0]*500**2
    rows = []
    for n in [32,64]:
        for sep in [4,8,16,32,64,128,256,512]:
            maps,weight = sample(sol,sep,n)
            for label,A,B in cases:
                s,p = measure(maps,weight,A,B)
                H = A.T@B
                leading = 3*C*C*(3*H[2,2]-np.trace(H))
                rows.append([n,sep,label,s,p,sep**4*s,sep**4*p,leading])
    cut = len(rows)//2
    np.testing.assert_allclose([r[5:7] for r in rows[:cut]],
                               [r[5:7] for r in rows[cut:]],rtol=1e-5,atol=1e-8)
    save(out,'tails','samples distance case normalized product scaled_normalized scaled_product leading',rows)
    power = []
    for label,_,_ in cases:
        a,b = [r for r in rows if r[0]==64 and r[2]==label][-2:]
        if abs(b[-1])<1e-9:
            assert max(abs(b[5]),abs(b[6]))<1e-5
            continue
        powers = np.log2(np.abs(np.array(a[3:5])/b[3:5]))
        np.testing.assert_allclose(powers,[4,4],atol=.01)
        np.testing.assert_allclose(b[5:7],b[-1],rtol=.001)
        power.append([label,*powers])
    save(out,'powers','case normalized product',power)
    print(C)


if __name__=='__main__':
    run(Path(sys.argv[1]))
