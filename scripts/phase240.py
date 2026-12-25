"""Evaluate the eight global Freudenthal diagonals on identical O(4) fields."""
from itertools import permutations
from phase238 import Box, B, T, np, norm, DEVICE, geometry, OUT as BASE

PREV=BASE.parent/'phase239'
OUT=BASE.parent/'phase240'
OUT.mkdir(exist_ok=True,parents=True)


class Paired(Box):
    def __init__(self,L):
        super().__init__(L)
        _,_,shifts=geometry(L)
        self.rules=[]
        indices=[]
        for mu in range(4):
            axes=[x for x in range(4) if x!=mu]
            indices.append([])
            for mask in range(8):
                bits=sum(((mask>>a)&1)<<i for i,a in enumerate(axes))
                # Reversing all three directions gives the same tetrahedra.
                indices[-1].append(bits if bits<4 else 7-bits)
        self.lookup=T.tensor(indices,device=DEVICE)
        for bits in range(4):
            faces=[]
            signs=[]
            for mu in range(4):
                axes=[x for x in range(4) if x!=mu]
                flip={a for n,a in enumerate(axes) if bits>>n&1}
                for order in permutations(axes):
                    faces.append(T.stack([shifts[tuple(sorted(flip^set(order[:i])))]
                                          for i in range(4)],1))
                    signs.append((-1)**len(flip))
            self.rules.append((T.stack(faces).reshape(-1,4),
                               self.sign*T.tensor(signs,device=DEVICE)[None,:,None]))
        self.mask=T.eye(4,dtype=T.bool,device=DEVICE)
        self.k2=(2*T.sin(T.arange(1,3,dtype=T.double,device=DEVICE)*np.pi/L))**2

    def project(self,x,targets,rule):
        # Cramer numerators for every target. Antipodal mean counts either
        # common sign at half weight. Use cyclic minors with alternating sign.
        faces,sign=rule
        a=x[:,faces]
        minors=[]
        for i in range(4):
            b,c,d,e=a[...,[(i+1)%4,(i+2)%4,(i+3)%4]].unbind(2)
            r=T.linalg.cross(d,e)
            q=T.linalg.cross(b,c)
            minors.append((-1)**i*T.stack([(c*r).sum(-1),-(b*r).sum(-1),
                                            (e*q).sum(-1),-(d*q).sum(-1)],-1))
        cof=T.stack(minors,-1)
        det=(a[:,:,0]*cof[:,:,0]).sum(-1)
        weight=.5*det.sign()*(det.abs()>1.e-13)
        out=[]
        for v in targets.split(8,1):
            t=(cof.flatten(1,2)@v.transpose(1,2)).reshape(len(x),-1,4,len(v[0]))
            hit=(t>0).all(2)|(t<0).all(2)
            z=(hit*weight[...,None]).reshape(len(x),24,-1,len(v[0]))
            z=z*sign[0,:,0][None,:,None,None]
            out.append(z.reshape(len(x),4,6,-1,len(v[0])).sum(2))
        return T.cat(out,-1)  # B,mu,site,pole

    def fields(self,x,v):
        local=T.stack([self.project(x,v,r) for r in self.rules],1)
        # B,mu,choice,site,pole
        return T.stack([local[:,self.lookup[i],i] for i in range(4)],1)

    def spectrum(self,j):
        # B,mu,choice,site,pole
        f=T.einsum('st,bmusp->bmutp',self.basis,j)
        f=f.reshape(len(j),4,-1,2,2,4,j.size(-1))
        m=j.size(-1)
        power=(f.sum(-1).square()-f.square().sum(-1))/(m*(m-1))
        return (power.sum(3)*(~self.mask)[:,None,None,:]).sum((1,4))/(12*self.k2)

    def diagonal(self,j):
        # B,mu,site,pole. Fourier products give all displacements.
        L=self.L
        m=j.size(-1)
        f=T.fft.fftn(j.reshape(len(j),4,L,L,L,L,m),dim=(2,3,4,5),norm='ortho')
        s=(f.sum(-1).abs().square()-f.abs().square().sum(-1))/(m*(m-1))
        c=T.fft.ifftn(s,dim=(2,3,4,5)).real
        vals=[[],[]]
        for a in range(4):
            for b in range(a):
                for sign in (-1,1):
                    idx=[0]*4
                    idx[a],idx[b]=1,sign
                    h=c[(slice(None),slice(None),*idx)]
                    for mu in range(4):
                        vals[int(mu in (a,b))].append(h[:,mu])
        return T.stack([T.stack(w).mean(0) for w in vals],1)

    def measure(self,u,poles):
        v=T.stack([norm(T.randn(B,1,4,device=DEVICE,dtype=T.double))[:,0]
                   for _ in range(poles)],1)
        j=self.fields(u.double(),v)
        div=sum(j[:,i,:,self.forward[:,i]]-j[:,i] for i in range(4))
        ok=(div==0).all((2,3))
        assert ok[:,0].all()
        avg=j.mean(2)
        r=self.spectrum(T.cat([j,avg[:,:,None]],2))
        shell=self.diagonal(j[:,:,0])
        return T.cat([ok.double(),r.flatten(1),shell,self.diagonal(avg)],1).cpu().numpy()


def run():
    for poles in (32,64):
        for L in (6,8,10):
            with np.load(PREV/f'L{L}_{poles}.npz') as prev:
                beta,seed=float(prev['beta']),int(prev['seed'])
                box=Paired(L)
                a,m=box.run(beta,seed,48,64,poles)
                np.testing.assert_allclose(a,prev['obs'],atol=1e-10,rtol=0)
                k=box.k2.cpu().numpy()
                np.testing.assert_allclose(m[:,:,8:10]*k,prev['power'][:,:,1:3],atol=1e-12,rtol=0)
                np.testing.assert_allclose(m[:,:,26:28].mean(2),prev['shells'][:,:,2],atol=1e-12,rtol=0)
            np.savez_compressed(OUT/f'L{L}_{poles}.npz',obs=a,valid=m[:,:,:8].astype(bool),
                                R=m[:,:,8:26].reshape(64,B,9,2),shell=m[:,:,26:].reshape(64,B,2,2),
                                seed=seed,beta=beta)


if __name__=='__main__':
    run()
