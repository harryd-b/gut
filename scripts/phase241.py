"""Translation-averaged flux powers with matched sharp and smooth probes."""
from phase240 import Paired, T, B, np, norm, DEVICE, OUT as PREV

OUT=PREV.parent/'phase241'
OUT.mkdir(exist_ok=True,parents=True)


def windows(L):
    n=np.arange(L)
    k=4*np.sin(np.pi*n/L)**2
    grids=np.indices((L,)*4).reshape(4,-1)
    total=k[grids].sum(0)
    weights=[]
    norms=[]
    for mu in range(4):
        t=np.delete(grids,mu,axis=0)
        rows=[]
        for b in range(1,L+1):
            box=abs(np.fft.fft((n<b).astype(float)))**2
            sharp=box[t].prod(0)
            rows.extend([sharp,sharp*np.exp(-(b/4)**2*total)])
        w=np.array(rows)
        weights.append(w/L**4)
        norms.append(w@k[t].sum(0)/L**4)
    np.testing.assert_allclose(norms,np.tile(norms[0],(4,1)),atol=1e-10)
    np.testing.assert_allclose(norms[0][:-2:2],6*np.arange(1,L)**2)
    return np.array(weights),norms[0].reshape(L,2)


class Flux(Paired):
    def __init__(self,L):
        super().__init__(L)
        weights,self.normalizer=windows(L)
        self.w=T.tensor(weights,device=DEVICE)
        self.step=0

    def measure(self,u,poles):
        v=T.stack([norm(T.randn(B,1,4,device=DEVICE,dtype=T.double))[:,0]
                   for _ in range(poles)],1)
        j=self.fields(u.double(),v)
        div=sum(j[:,i,:,self.forward[:,i]]-j[:,i] for i in range(4))
        ok=(div==0).all((2,3))
        avg=j.mean(2)
        r=self.spectrum(T.cat([j,avg[:,:,None]],2))
        np.testing.assert_array_equal(ok.cpu().numpy(),self.valid[self.step])
        np.testing.assert_allclose(r.cpu().numpy(),self.ref[self.step],atol=1e-12,rtol=0)
        self.step+=1
        L=self.L
        def cross(x):
            return (x.sum(-1).abs().square()-x.abs().square().sum(-1))/(poles*(poles-1))
        powers=[]
        for mu in range(4):
            x=T.cat([j[:,mu],avg[:,mu,None]],1)
            f=T.fft.fftn(x.reshape(B,9,L,L,L,L,poles),dim=(2,3,4,5),norm='ortho')
            val=cross(f).reshape(B,9,-1)@self.w[mu].T
            del f
            if self.step==1:
                direct=x
                for a in range(4):
                    if a!=mu:
                        direct=direct+direct[:,:,self.forward[:,a]]
                assert (cross(direct).mean(2)-val[:,:,2]).abs().max()<1e-11
            powers.append(val)
        return T.stack(powers).mean(0).reshape(B,9,L,2).cpu().numpy()


def run():
    for m in (32,64):
        for L in (6,8,10):
            with np.load(PREV/f'L{L}_{m}.npz') as prev:
                box=Flux(L)
                box.valid,box.ref=prev['valid'],prev['R']
                seed,beta=int(prev['seed']),float(prev['beta'])
                a,p=box.run(beta,seed,48,64,m)
                np.testing.assert_allclose(a,prev['obs'],atol=1e-10,rtol=0)
                print('max full slice',abs(p[box.valid.all(-1)][:,:,-1]).max(),flush=True)
                np.savez_compressed(OUT/f'L{L}_{m}.npz',flux=p,norm=box.normalizer,
                                    valid=box.valid,obs=a,seed=seed,beta=beta)


if __name__=='__main__':
    run()
