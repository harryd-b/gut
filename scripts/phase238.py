"""Matched finite-volume constrained O(4) ensemble. Run pilot before production."""
from phase237 import T, np, geometry, norm, dot, DEVICE, OUT as PREV
from itertools import permutations
import sys

OUT=PREV.parent/'phase238'
OUT.mkdir(exist_ok=True,parents=True)
B=8


class Box:
    def __init__(self,L):
        self.L=L
        near,self.halves,s=geometry(L)
        self.forward=near[:,::2]
        faces=[]
        signs=[]
        for mu in range(4):
            for i,j,k in permutations(a for a in range(4) if a!=mu):
                faces.append(T.stack([s[tuple(sorted(t))] for t in ((),(i,),(i,j),(i,j,k))],1))
                signs.append(-(-1)**(mu+int(i>j)+int(i>k)+int(j>k)))
        self.faces=T.stack(faces).reshape(-1,4)
        self.sign=T.tensor(signs,device=DEVICE)[None,:,None]
        coords=T.stack(T.unravel_index(s[()],(L,)*4),1).double()
        theta=T.cat([coords,2*coords],1)*(2*np.pi/L)
        self.basis=T.cat([theta.cos(),theta.sin()],1)/L**2

    def current(self,u,split=False):
        # Same two antipodes and triangulation as phase 237.
        a,b,c,d=u.double()[:,self.faces].unbind(2)
        x,y,z,w=[v[...,1:] for v in (a,b,c,d)]
        r=T.linalg.cross(z,w)
        q=T.linalg.cross(x,y)
        h,i,j,k=[(v*t).sum(-1) for v,t in ((y,r),(x,r),(w,q),(z,q))]
        same=((h>0)&(i<0)&(j>0)&(k<0))|((h<0)&(i>0)&(j<0)&(k>0))
        det=a[...,0]*h-b[...,0]*i+c[...,0]*j-d[...,0]*k
        val=det.sign()*same*(det.abs()>1.e-13)
        def reduce(v):
            return (v.reshape(len(u),24,-1)*self.sign).reshape(len(u),4,6,-1).sum(2).transpose(1,2)
        plus=reduce(val*(det*h>0))
        minus=reduce(val*(det*h<0))
        def div(field):
            return sum(field[:,self.forward[:,m],m]-field[:,:,m] for m in range(4))
        field=T.stack([plus,minus],-1) if split else (plus+minus)/2
        return field,(div(plus)==0).all(1)&(div(minus)==0).all(1)

    def update(self,u,beta):
        v=u.clone()
        order=[(reflect,sites,near) for reflect in (False,True) for sites,near in self.halves]
        if T.rand(()).item()<.5:
            order.reverse()
        for _ in range(5):
            for reflect,sites,near in order:
                x=v[:,sites]
                h=v[:,near].sum(2)
                if reflect:
                    h=norm(h)
                    v[:,sites]=norm(2*dot(x,h)*h-x)
                else:
                    y=norm(x+.45/beta**.5*T.randn_like(x))
                    v[:,sites]=T.where(T.rand_like(x[...,:1]).log()<beta*dot(y-x,h),y,x)
        _,ok=self.current(v)
        return T.where(ok[:,None,None],v,u),ok

    def scale(self,u,beta):
        x=u.double()
        y=x[:,self.forward]
        link=(x[:,:,None,:]*y).sum(-1).mean((1,2))
        m=x.transpose(1,2)@y.reshape(B,-1,16)
        m=m.reshape(B,4,4,4)
        wedge=(m-m.transpose(1,3)).square().sum((1,3)).mean(1)/2
        return T.stack([link,x.mean(1).norm(dim=1),self.L**2*(beta*link-beta**2*wedge/(3*self.L**4))],1)

    def measure(self,u,poles):
        modes=[]
        checks=[]
        x=u.double()
        for _ in range(poles):
            v=norm(T.randn(B,1,4,device=DEVICE,dtype=x.dtype))
            v[:,:,0]-=1
            v=norm(v)
            rot=x-2*dot(x,v)*v
            rot[:,:,3]*=-1  # orientation preserving
            j,ok=self.current(rot,split=True)
            checks.append(ok)
            modes.append(self.basis.T@j.flatten(2))
        assert T.stack(checks).all()
        f=T.stack(modes,1).reshape(B,poles,2,2,4,4,2)
        return f.cpu().numpy()

    def run(self,beta,seed,warm,n,poles=0):
        T.manual_seed(seed)
        u=norm(T.randn(B,self.L**4,4,device=DEVICE))
        u=norm(.09*u+.5)
        u[:B//2]=.5
        obs=[]
        modes=[]
        for step in range(-warm,n):
            u,ok=self.update(u,beta)
            if step>=0:
                obs.append(T.cat([self.scale(u,beta),ok[:,None]],1))
                if poles:
                    modes.append(self.measure(u,poles))
        a=T.stack(obs).cpu().numpy()
        print(self.L,beta,a.mean((0,1)),flush=True)
        return a,np.array(modes)


def pilot():
    rows=[]
    for L,grid in [(10,[1.2]),(8,[1.35,1.8]),(6,[2.,3.])]:
        box=Box(L)
        for beta in grid:
            a,_=box.run(beta,23800+len(rows),24,32)
            rows.append([L,beta,*a.mean((0,1))])
    np.savetxt(OUT/'pilot.csv',rows,delimiter=',',header='L,beta,link,mag,H,accept')


if __name__=='__main__' and sys.argv[1]=='pilot':
    pilot()


if __name__=='__main__' and sys.argv[1]=='run':
    grid=np.loadtxt(OUT/'pilot.csv',delimiter=',')
    for L in (6,8,10):
        g=grid[grid[:,0]==L]
        beta=float(np.interp(grid[0,4],g[:,4],g[:,1]))
        seed=23810+L
        box=Box(L)
        a,m=box.run(beta,seed,48,64,32)
        np.savez_compressed(OUT/f'split{L}.npz',obs=a,modes=m,beta=beta,seed=seed)
