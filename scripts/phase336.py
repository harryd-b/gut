"""Finite displacement scan in the flat product model, forward order."""
import csv
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import toeplitz, solveh_banded
from numpy.polynomial.legendre import leggauss, legvander
import torch
from phase334 import neutral, sign, s, previous, save, pi
from phase282core import solve

out = previous.parent/'phase336'
out.mkdir(exist_ok=True)
device = 'cuda' if torch.cuda.is_available() else 'cpu'
torch.set_default_dtype(torch.float64)


def tensor(x):
    return torch.as_tensor(np.array(x),device=device,dtype=torch.float64)


def inputs():
    with (previous.parent/'phase335/modes.csv').open() as f:
        row = next(r for r in csv.DictReader(f) if r['outer']=='80' and
                   r['order']=='forward' and r['mode']=='relaxed_shift')
    dx,turn = [np.array([float(row[key+str(j)]) for j in range(1,11)]) for key in ('dx','turn')]
    assert abs(dx@dx-1)<1e-10
    return next(neutral(2e-5,100,2e-8))[1],solve(0.,2e-5,100,2e-8),dx-dx[0],turn[1:]-turn[0]


def greens(r,h,lmax,m):
    # v=sqrt(r)*potential. Eighth order centred -d^2 on an extended grid.
    pad = int(np.ceil(13/h))
    R = np.exp(np.arange(-pad,len(r)+pad)*h)*r[0]
    col = np.zeros(len(R))
    col[:5] = [205/72,-8/5,1/5,-8/315,1/560]
    base = np.repeat((col[:5]/h**2)[:,None],len(R),axis=1)
    rhs = np.zeros((len(R),len(r)),order='F')
    rhs[pad:-pad] = np.eye(len(r))
    result = torch.empty((lmax,len(r),len(r)),device=device)
    scale = h/np.sqrt(np.outer(r,r))
    for l in range(lmax):
        base[0] = col[0]/h**2+(m*R)**2+(l+.5)**2
        inv = solveh_banded(base,rhs,lower=True)[pad:-pad]
        result[l].copy_(tensor(scale*inv))
    return result


class Grid:
    def __init__(self,data,n,k):
        self.core,self.bare,self.dx,self.turn = data
        self.n,self.k = n,k
        y,self.h = np.linspace(-7,3.8,n,retstep=True)
        self.r = r = np.exp(y)
        self.mu,w = leggauss(k)
        P = legvander(self.mu,k-1)*np.sqrt(2*np.arange(k)+1)
        self.project = tensor(P*w[:,None]/2)
        # Legendre collocation derivative via barycentric weights.
        weights = (-1.)**np.arange(k)*np.sqrt((1-self.mu**2)*w)
        M = weights[None,:]/weights[:,None]/(self.mu[:,None]-self.mu+np.eye(k))
        self.dm = tensor((M-np.diag(M.sum(1))).T)
        col = np.zeros(n)
        col[1:5] = [-4/5,1/5,-4/105,1/280]
        D = toeplitz(col,-col)
        # One-sided differentiation at both edges.
        for i in range(4):
            D[i,:9] = np.linalg.solve(np.vander(np.arange(9)-i,9,increasing=True).T,np.eye(9)[1])
            D[-1-i,-9:] = -D[i,:9][::-1]
        self.dy = tensor(D/self.h)
        self.massive,self.photon = [greens(r,self.h,k,m) for m in (1,0)]
        self.signs = tensor(sign.T[:,:,None,None])
        self.expected = tensor(s)
        yr = np.linspace(-10,4.5,1201)
        F,u,H,v = self.core.sol(yr)[:4]
        B,b = self.bare.sol(yr)[:2]
        self.profiles = tensor(np.stack([F,u,H,v,B-F,b-u]))
        self.weight = tensor(np.exp(yr)*(yr[1]-yr[0])/(8*pi))
        self.weight[[0,-1]] *= .5
        self.pos = torch.zeros((4,10,n,k),device=device)

    def place(self,d):
        r = self.r[:,None]
        rho = r*np.sqrt(1-self.mu**2)
        height = r*self.mu-d*self.dx[:,None,None]
        distance = np.hypot(rho,height)
        y = np.log(distance)
        assert y.min()>np.log(2e-5) and y.max()<np.log(100)
        f = self.core.sol(y.ravel()).reshape(8,*y.shape)
        angle = f[2].copy()
        angle[0] = f[0,0]
        change = np.zeros_like(angle)
        change[0] = self.bare.sol(y[0].ravel())[0].reshape(y[0].shape)-angle[0]
        self.pos.copy_(tensor(np.stack([angle,change,rho/distance,height/distance])))

    def energy(self,x):
        # x[0] interpolates the primary. x[1:10] scale secondary profiles.
        scale = torch.cat((torch.ones_like(x[:1]),x[1:10]))[:,None,None]
        turn = torch.cat((torch.zeros_like(x[:1]),x[10:]))[:,None,None]
        angle = scale*self.pos[0]+x[0]*self.pos[1]
        c = angle.cos()
        a = angle.sin()
        X,Y,Z = a*self.pos[2]*turn.cos(),a*self.pos[2]*turn.sin(),a*self.pos[3]
        X,Y,Z = [q[:,None]*self.signs for q in (X,Y,Z)]
        w,p,q,z = c[0],X[0],Y[0],Z[0]
        for j in range(1,10):
            t,i,h,l = c[j],X[j],Y[j],Z[j]
            w,p,q,z = (w*t-p*i-q*h-z*l,w*i+p*t+q*l-z*h,
                       w*h+q*t+z*i-p*l,w*l+z*t+p*h-q*i)
        jac = (2/pi)*((self.dy@w)*(z@self.dm)-(w@self.dm)*(self.dy@z))
        coeff = (jac@self.project).permute(2,1,0)
        error = (self.h*coeff[0].sum(0)-self.expected).abs().max()
        mean = coeff.mean(2,keepdim=True)
        rel = coeff-mean
        em = (mean*(self.photon@mean)).sum()/(8*pi)
        massive = (rel*(self.massive@rel)).sum()/(12*8*pi)
        F,u,H,v,df,du = self.profiles
        primary = ((u+x[0]*du)**2+2*(F+x[0]*df).sin()**2)@self.weight
        amp = x[1:10,None]
        secondary = (((amp*v)**2+2*(amp*H).sin()**2)@self.weight).sum()
        total = primary+secondary+em+massive
        return torch.stack([total,primary,secondary,em,massive,error])

    def prepare(self):
        self.place(0)
        self.x = tensor(frozen).requires_grad_()
        def step():
            self.values = self.energy(self.x)
            self.grad, = torch.autograd.grad(self.values[0],self.x)
        self.step = step
        if device=='cuda':
            stream = torch.cuda.Stream()
            stream.wait_stream(torch.cuda.current_stream())
            with torch.cuda.stream(stream):
                for _ in range(3):
                    step()
            torch.cuda.current_stream().wait_stream(stream)
            self.graph = torch.cuda.CUDAGraph()
            with torch.cuda.graph(self.graph):
                step()
            self.step = self.graph.replay

    def compute(self,x):
        self.x.detach().copy_(tensor(x))
        self.step()
        z = torch.cat([self.values,self.grad]).detach().cpu().numpy()
        return z[:6],z[6:]


frozen = np.r_[0.,np.ones(9),np.zeros(9)]
isolated = np.r_[1.,np.zeros(18)]


def fit(g,start):
    def objective(x):
        a,b = g.compute(x)
        return a[0],b
    res = minimize(objective,start,jac=True,method='BFGS',
                   options=dict(gtol=2e-8,maxiter=180,hess_inv0=np.diag([70.]+[300.]*9+[350.]*9)))
    a,b = g.compute(res.x)
    return res.x,a,np.max(abs(b)),res.nit


def scan(data,n,k,distances,prior=None):
    g = Grid(data,n,k)
    g.prepare()
    rows = []
    seed = frozen.copy()
    for d in distances:
        g.place(d)
        raw = g.compute(frozen)[0]
        if prior is None:
            results = [fit(g,seed),fit(g,isolated)]
            if d>=.3:
                # Choose the stronger signed amplitude drive at 0 or pi independently.
                flip = isolated.copy()
                flip[10:] = pi
                p,q = [g.compute(t)[1][1:10] for t in (isolated,flip)]
                flip[10:] = pi*(abs(q)>abs(p))
                results += [fit(g,flip),fit(g,np.r_[.4,np.full(9,.5),np.linspace(-2,2,9)])]
        else:
            results = [fit(g,np.array(prior[len(rows)][-19:]))]
        x,a,grad,it = min(results,key=lambda z:z[1][0])
        spread = max(z[1][0] for z in results)-a[0]
        seed = x
        print(n,d,round(a[0],9),'grad %.2g err %.2g spread %.2g'%(grad,a[-1],spread),it,flush=True)
        rows.append([n,k,d,raw[0],raw[-1],*a,grad,it,len(results),spread,*x])
    if prior is None:
        seed = np.array(rows[-1][-19:])
        for row in reversed(rows):
            g.place(row[2])
            x,a,grad,it = fit(g,seed)
            row[13] += 1
            row[14] = max(row[14],a[0]-row[5])
            if a[0]<row[5]:
                row[14] += row[5]-a[0]
                row[5:13] = [*a,grad,it]
                row[-19:] = x
            seed = np.array(row[-19:])
    return rows


def verify(data,fine):
    g = Grid(data,721,160)
    checks = []
    with torch.no_grad():
        for row in fine:
            if row[2] not in (0,.5,1,2,4,6,7,8):
                continue
            g.place(row[2])
            a,b = [g.energy(tensor(x)).cpu().numpy() for x in (frozen,row[-19:])]
            checks.append([row[2],a[0],a[-1],b[0],b[-1],a[0]-row[3],b[0]-row[5]])
    save(out,'refinement','D frozen frozen_error mass error delta_frozen delta_mass',checks)
    print('third grid',checks[-1])
    assert max(abs(row[-1]) for row in checks)<1e-7


def report(rows,fine):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    a,b = np.array(rows),np.array(fine)
    d,raw,mass = b[:,2],b[:,3],b[:,5]
    force = np.diff(mass)/np.diff(d)
    mid = (d[1:]+d[:-1])/2
    save(out,'force','left right midpoint mean_inward_force',zip(d[:-1],d[1:],mid,force))
    curvature = 2*(mass[1]-mass[0])/d[1]**2
    print('curvature',curvature,'peak force',max(force),'min',min(force))
    print('max errors',np.max(abs(a-b),axis=0)[[3,5]],max(b[:,4]),max(b[:,10]))
    assert abs(curvature-.0278966983)<1e-5
    assert abs(mass[0]-.142878289)<1e-7
    assert max(b[:,11])<1e-6 and max(b[:,10])<1e-5
    assert max(abs(a[:,5]-mass))<1e-5
    assert np.all(mass<=raw+1e-8) and np.all(mass<=.15608976+1e-7)
    fig,ax = plt.subplots(1,2,figsize=(11,4.6),gridspec_kw={'width_ratios':[1.35,1]})
    for panel in ax:
        panel.spines[['top','right']].set_visible(False)
        panel.grid(axis='y',color='#dfe6e9')
        panel.set_xlabel('Displacement D  (model units)')
    ax[0].plot(d,raw,'o-',color='#ac562a',ms=3,label='Fixed shapes and axes')
    ax[0].plot(d,mass,'o-',color='#006e70',ms=3,label='Relaxed profiles and axes')
    ax[0].axhline(.15608976,ls='--',color='#566277',label='Isolated primary')
    ax[0].set_ylabel('Total mass  (model units)')
    ax[0].legend(frameon=False,fontsize=9,loc='lower right')
    ax[1].stairs(force,d,color='#006e70',fill=True,alpha=.85)
    ax[1].set_ylabel('Mean inward force  (model units)')
    ax[1].set_ylim(bottom=0)
    ax[0].set_title('Energy along the weakest shift',loc='left',weight='bold')
    ax[1].set_title('Restoring force by interval',loc='left',weight='bold')
    fig.tight_layout(pad=1.6)
    fig.savefig(out/'binding.png',dpi=165)
    plt.close(fig)


if __name__=='__main__':
    data = inputs()
    ds = [0,.015,.03,.06,.1,.2,.3,.4,.5,.6,.7,.8,.9,1,1.25,1.5,1.75,2,2.5,3,3.5,4,5,6,7,8]
    rows = scan(data,181,32,ds)
    columns = ('n k D frozen frozen_error mass primary secondary photon massive error grad iterations starts spread shape '+
               ' '.join('amplitude'+str(i) for i in range(2,11))+' '+' '.join('turn'+str(i) for i in range(2,11)))
    save(out,'coarse',columns,rows)
    fine = scan(data,361,80,ds,rows)
    save(out,'curve',columns,fine)
    report(rows,fine)
    verify(data,fine)
