"""Periodic O(4) unit maps. Run with Python, PyTorch and NumPy."""
import csv
from itertools import permutations,product
from pathlib import Path
import numpy as np
import torch as T

OUT=Path(__file__).resolve().parents[1]/'data'/'phase237'
DEVICE='cuda' if T.cuda.is_available() else 'cpu'
CASES=[(8,0.),(6,1.),(8,1.),(12,1.),(8,2.25),(16,.5625)]
BATCH=8


def dot(x,y):
    return (x*y).sum(-1,keepdim=True)


def norm(x):
    return x/T.linalg.vector_norm(x,dim=-1,keepdim=True)


def geometry(L):
    grid=T.arange(L**4,device=DEVICE).reshape([L]*4)
    def shift(axes):
        return grid.roll([-1]*len(axes),list(axes)).flatten() if axes else grid.flatten()
    neighbors=T.stack([grid.roll(s,d).flatten() for d in range(4) for s in (-1,1)],1)
    parity=sum(T.unravel_index(grid.flatten(),grid.shape))%2
    halves=[(parity==i).nonzero().flatten() for i in (0,1)]
    return neighbors,[(i,neighbors[i]) for i in halves],{
        a:shift(a) for n in range(5) for a in __import__('itertools').combinations(range(4),n)}


def sweep(u,halves,beta):
    # Symmetric angular proposal followed by a measure-preserving reflection.
    for reflect in (False,True):
        for sites,near in halves:
            h=u[:,near].sum(2)
            v=u[:,sites]
            if reflect:
                h=norm(h)
                new=norm(2*dot(v,h)*h-v)
            else:
                trial=norm(v+.45/beta**.5*T.randn_like(v))
                ok=T.rand_like(v[...,:1]).log()<beta*dot(trial-v,h)
                new=T.where(ok,trial,v)
            u[:,sites]=new


def triple(x,y,z):
    return dot(x,T.linalg.cross(y,z)).squeeze(-1)


def currents(u,shifts):
    # Current on oriented three-faces. Freudenthal tetrahedra, globally shared diagonals.
    u=u.double()
    pre=[]
    smooth=[]
    hits=T.zeros(len(u),device=u.device,dtype=u.dtype)
    for mu in range(4):
        axes=tuple(i for i in range(4) if i!=mu)
        corners={s:u[:,shifts[s]] for s in shifts if mu not in s}
        v0=corners[()]
        v3=corners[axes]
        totals=T.zeros((*u.shape[:2],2),device=u.device,dtype=u.dtype)
        for i,j,k in permutations(axes):
            v1,v2=corners[(i,)],corners[tuple(sorted((i,j)))]
            a,b,c,d=[v[...,1:] for v in (v0,v1,v2,v3)]
            co=T.stack([triple(b,c,d),-triple(a,c,d),triple(a,b,d),-triple(a,b,c)],-1)
            same=(co>0).all(-1)|(co<0).all(-1)
            first=T.stack([v[...,0] for v in (v0,v1,v2,v3)],-1)
            det=(first*co).sum(-1)
            hit=same&(det.abs()>1.e-13)
            plus=det*co[...,0]>0
            orient=(-1)**(mu+int(i>j)+int(i>k)+int(j>k))
            # Minus sign gives the decreasing hedgehog positive degree.
            totals-=orient*(det.sign()*hit)[...,None]*T.stack([plus,~plus],-1)
            hits+=hit.sum(1)
        pre.append(totals)
        center=sum(corners.values())/8
        deriv=[sum((1 if j in s else -1)*v for s,v in corners.items())/4 for j in axes]
        a,b,c,d=[v[...,1:] for v in (center,*deriv)]
        det=(center[...,0]*triple(b,c,d)-deriv[0][...,0]*triple(a,c,d)
             +deriv[1][...,0]*triple(a,b,d)-deriv[2][...,0]*triple(a,b,c))
        smooth.append((-1)**(mu+1)*det/(2*np.pi**2))
    P=T.stack(pre,2)
    J=T.stack(smooth,2)
    return T.cat([P,J[...,None]],3),hits/(24*u.shape[1])


def observe(u,L,near,shifts):
    j,hits=currents(u,shifts)
    div=sum(j[:,shifts[(i,)],i]-j[:,:,i] for i in range(4))
    # Degree of a boundary is the same at either regular target pole.
    assert T.equal(div[:, :, 0],div[:, :, 1])
    link=sum(dot(u,u[:,near[:,2*i]]).mean((1,2)) for i in range(4))/4
    mag=T.linalg.vector_norm(u.mean(1),dim=-1)
    basic=[link,mag,hits,(div[:,:,0]!=0).double().mean(1),div[:,:,0].abs().mean(1)]
    J=j.reshape(len(u),L,L,L,L,4,3)
    # Axial modes avoid ambiguity of the staggered face convention.
    for axis in range(4):
        lines=J.sum(tuple(i+1 for i in range(4) if i!=axis))
        for mode in (1,2):
            angle=T.arange(L,device=u.device,dtype=j.dtype)*(2*np.pi*mode/L)
            F=(lines*T.exp(1j*angle)[None,:,None,None]).sum(1)/L**2
            basic.extend([F.real,F.imag])
    return T.stack(basic[:5],1).cpu().numpy(),T.stack(basic[5:],1).cpu().numpy()


def validate():
    # Static degree-one compact texture on the three-torus with regular target values.
    from phase207 import core,eye
    L=12
    near,_,shifts=geometry(L)
    x=np.arange(L)-L/2+.21
    p=np.stack(np.meshgrid(x,x,x,indexing='ij'),axis=-1)/6
    v=core(p,eye)
    Q=np.linalg.qr(np.random.default_rng(237).normal(size=(4,4)))[0]
    Q[:,0]*=np.sign(np.linalg.det(Q))
    u=T.tensor(np.stack([v@Q,(v*[1,-1,-1,-1])@Q]),device=DEVICE)
    u=u.reshape(2,-1,4).repeat(1,L,1)
    j,_=currents(u,shifts)
    charge=j[:,:,0,:].reshape(2,L,-1,3).sum(2)
    print('degree control',charge[:,0].cpu().numpy(),flush=True)
    assert (charge[0,:,:2]==1).all() and (charge[1,:,:2]==-1).all()


def run(samples=64,burn=200,spacing=5):
    OUT.mkdir(exist_ok=True,parents=True)
    validate()
    for index,(L,beta) in enumerate(CASES):
        T.manual_seed(23700+index)
        near,halves,shifts=geometry(L)
        u=norm(T.randn(BATCH,L**4,4,device=DEVICE))
        u[:BATCH//2]=T.tensor([.5,.5,.5,.5],device=DEVICE)
        for _ in range(burn if beta else 0):
            sweep(u,halves,beta)
        a,b=[],[]
        for s in range(samples):
            if not beta:
                u=norm(T.randn_like(u))
            else:
                for _ in range(spacing):
                    sweep(u,halves,beta)
            obs,modes=observe(u,L,near,shifts)
            a.append(obs)
            b.append(modes)
        print(index,L,beta,np.mean(a,axis=(0,1)),flush=True)
        np.savez_compressed(OUT/('case%d.npz'%index),obs=a,modes=b,L=L,beta=beta,
                            burn=burn,spacing=spacing,seed=23700+index)


if __name__=='__main__':
    run()

