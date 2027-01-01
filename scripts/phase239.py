"""Position-space winding correlations for matched Phase 238 ensembles."""
from phase238 import Box, B, OUT as PREV, T, np, norm, dot, DEVICE

OUT=PREV.parent/'phase239'
OUT.mkdir(exist_ok=True,parents=True)


class RangeBox(Box):
    def measure(self,u,poles):
        L=self.L
        x=u.double()
        checks=[]
        modes=[]
        fields=[]
        for _ in range(poles):
            v=norm(T.randn(B,1,4,device=DEVICE,dtype=x.dtype))
            v[:,:,0]-=1
            v=norm(v)
            rot=x-2*dot(x,v)*v
            rot[:,:,3]*=-1
            j,ok=self.current(rot,split=True)
            checks.append(ok)
            modes.append(self.basis.T@j.flatten(2))
            fields.append(j.mean(-1))
        assert T.stack(checks).all()
        f=T.stack(modes,1).reshape(B,poles,2,2,4,4,2)
        if self.ref is not None:
            np.testing.assert_allclose(f.cpu().numpy(),self.ref[self.step],rtol=0,atol=1e-12)
        self.step+=1
        J=T.stack(fields,1).reshape(B,poles,L,L,L,L,4)
        F=T.fft.fftn(J,dim=(2,3,4,5),norm='ortho')
        def cross(z):
            return (z.sum(1).abs().square()-z.abs().square().sum(1))/(poles*(poles-1))
        S=cross(F)
        P=[]
        for mu in range(4):
            idx=[0]*4
            idx[mu]=slice(None)
            line=F[(slice(None),slice(None),*idx)]
            assert line[:,:,1:,mu].abs().max()<1e-10
            P.append(cross(line[:,:,:,[a for a in range(4) if a!=mu]]).mean(-1))
        power=T.stack(P).mean(0)
        plane=T.fft.ifft(power,dim=1).real
        trace=T.fft.ifftn(S.mean(-1),dim=(1,2,3,4)).real
        # Direct check from coordinate-space products, independent of FFT.
        A=J.sum(1)
        nearest=((A*A.roll(1,1)).mean((1,2,3,4,5))-
                 (J*J.roll(1,2)).mean((2,3,4,5,6)).sum(1))/(poles*(poles-1))
        assert (nearest-trace[:,1,0,0,0]).abs().max()<1e-12
        return T.cat([power,plane,trace.flatten(1)],1).cpu().numpy()


if __name__=='__main__':
    for replay in (True,False):
        for L in (6,8,10):
            box=RangeBox(L)
            box.step=0
            with np.load(PREV/f'split{L}.npz') as prev:
                beta=float(prev['beta'])
                seed=int(prev['seed']) if replay else 23900+L
                box.ref=prev['modes'] if replay else None
                poles=32 if replay else 64
                a,m=box.run(beta,seed,48,64,poles)
                if replay:
                    np.testing.assert_allclose(a,prev['obs'],rtol=0,atol=1e-10)
            r=np.minimum(np.arange(L),L-np.arange(L))**2
            radii,idx=np.unique(sum(np.meshgrid(r,r,r,r,indexing='ij')),return_inverse=True)
            idx=idx.ravel()
            shells=np.stack([m[:,:,2*L:][:,:,idx==k].mean(-1) for k in range(len(radii))],-1)
            np.savez_compressed(OUT/f'L{L}_{poles}.npz',obs=a,beta=beta,seed=seed,
                                power=m[:,:,:L],plane=m[:,:,L:2*L],r2=radii,shells=shells)
