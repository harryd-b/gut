"""Check all choices by reflecting the field, then check degree on smooth maps."""
from phase240 import Paired, T, np, DEVICE
from phase238 import norm
from phase207 import core, eye


def check():
    T.manual_seed(240)
    L=6
    box=Paired(L)
    x=norm(T.randn(2,L**4,4,device=DEVICE,dtype=T.double))
    v=T.zeros(2,1,4,device=DEVICE,dtype=x.dtype)
    v[:,:,0]=1
    j=box.fields(x,v)
    coords=T.stack(T.unravel_index(T.arange(L**4,device=DEVICE),(L,)*4),1)
    def index(y):
        return sum((y[:,i]%L)*L**(3-i) for i in range(4))
    for mask in range(8):
        flip=T.tensor([mask>>i&1 for i in range(4)],device=DEVICE)
        s=1-2*flip
        h,_=box.current(x[:,index(coords*s)])
        for mu in range(4):
            offset=flip.clone()
            offset[mu]=0
            ref=h[:,index(coords*s-offset),mu]*s.prod()*s[mu]
            assert T.equal(ref,j[:,mu,mask,:,0])
    L=12
    box=Paired(L)
    y=(np.arange(L)-L/2+.21)/6
    a=core(np.stack(np.meshgrid(y,y,y,indexing='ij'),axis=-1),eye)
    u=T.tensor(np.stack([a,a*[1,-1,-1,-1]]),device=DEVICE).reshape(2,-1,4).repeat(1,L,1)
    poles=norm(T.randn(2,8,4,device=DEVICE,dtype=T.double))
    j=box.fields(u,poles)
    degree=j[:,0].reshape(2,8,L,-1,8).sum(3)
    assert (degree[0]==1).all() and (degree[1]==-1).all()
    print("All eight reflected counts and both signed texture checks passed")


if __name__=='__main__':
    check()
