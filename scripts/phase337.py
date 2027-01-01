"""Spatial induction in the neutral product core. Flat axisymmetric variations."""
import numpy as np
from scipy.optimize import minimize
from phase336 import Grid, inputs, torch, tensor, device, save, pi, out as last

out = last.parent/'phase337'
out.mkdir(exist_ok=True)


def whiten(basis,weight):
    # Rows are value, cylindrical derivatives and azimuthal derivative / rho.
    x = np.asarray(basis)
    grad = (x[:,1:]*np.sqrt(weight)).reshape(len(x),-1)
    eig,U = np.linalg.eigh(grad@grad.T)
    keep = eig>eig[-1]*1e-10
    return np.einsum('ij,jkn->ikn',(U[:,keep]/np.sqrt(eig[keep])).T,x)


class Spatial(Grid):
    def __init__(self,data,n,k,count,tail):
        super().__init__(data,n,k)
        r = self.r[:,None]
        rho = (r*np.sqrt(1-self.mu**2)).ravel()
        z = (r*self.mu).ravel()
        weight = (self.h*r*np.polynomial.legendre.leggauss(k)[1]/(16*pi)).ravel()
        # Derivatives here are Cartesian-length derivatives, not log derivatives.
        weight *= rho*rho+z*z
        self.wt = tensor(weight)
        self.zcoord = tensor(z)
        self.radius = tensor(np.hypot(rho,z))
        self.inside = tensor(np.clip(.5+(np.log(.8)-np.log(np.hypot(rho,z)))/self.h,0,1))
        self.external = tensor(np.polynomial.legendre.leggauss(k)[1]*r[-1,0]/(8*pi) if tail else np.zeros(k))
        radial,axial = [],[]
        widths = np.geomspace(.06,6,count)
        # Centred functions and independent axial lobes.
        centres = [(0,w) for w in widths]+[(t*d,w) for t in (-1,1)
                    for d,w in [(.35,.25),(1.,.36),(1.6,.68)]]
        for offset,width in centres:
            a = z-offset
            g = np.exp(-.5*(rho*rho+a*a)/width**2)/width
            radial.append([rho*g,g*(1-rho**2/width**2),-rho*a*g/width**2,g])
            axial.append([a*g,-rho*a*g/width**2,g*(1-a*a/width**2),0*g])
            axial.append([width*g,-rho*g/width,-a*g/width,0*g])
        # Projection onto the localised transverse gradient at z=1.
        probe = np.array(radial[-2])
        probe /= np.sqrt((weight*probe[1:]**2).sum())
        if tail:
            # Regular l=1 functions with algebraic decay, independent of reference data.
            denom = .8**2+rho*rho+z*z
            g = denom**(-1.5)
            radial.append([rho*g,g*(1-3*rho*rho/denom),-3*rho*z*g/denom,g])
            axial.append([z*g,-3*rho*z*g/denom,g*(1-3*z*z/denom),0*g])
            self.wt[-k:] *= .5
        R,Z = whiten(radial,weight),whiten(axial,weight)
        self.probe = (R[:,1:]*probe[1:]*weight).sum((1,2))
        np.testing.assert_allclose(self.probe@self.probe,1,atol=1e-7)
        self.R,self.Z = tensor(R.reshape(len(R),-1)),tensor(Z.reshape(len(Z),-1))
        self.nr,self.nz = len(R),len(Z)
        self.size = count+9*(2*self.nr+self.nz)
        self.count = count
        self.anchor = tensor(data[1].sol(np.log(self.r))[0])
        # Radial primary variations vanish at both ends. No relaxed solution enters.
        y = np.linspace(-10,4.5,1201)
        self.bare1d = tensor(data[1].sol(y)[:2])
        def primary_basis(r):
            t = r[None,:]/widths[:,None]
            return t*np.exp(-t*t/2)/np.sqrt(widths[:,None])
        rb = primary_basis(np.exp(y))
        db = rb*(1-(np.exp(y)[None,:]/widths[:,None])**2)
        mat = ((db*self.weight.cpu().numpy())@db.T+
               2*(rb*self.weight.cpu().numpy())@rb.T)
        norm = np.linalg.inv(np.linalg.cholesky(mat))
        self.primary = tensor(norm@primary_basis(self.r))
        self.rb,self.db = tensor(norm@rb),tensor(norm@db)
        self.unit = tensor(np.stack((np.sqrt(1-self.mu**2),self.mu)))
        self.factor = tensor(1.)
        self.x = tensor(np.zeros(self.size)).requires_grad_()
        self.prepare_graph()

    def fields(self,x):
        p = x[:self.count]
        cr,ct,cz = torch.split(x[self.count:].reshape(9,-1),[self.nr,self.nr,self.nz],dim=1)
        vals = [(coeff@basis).reshape(9,4,-1) for coeff,basis in
                ((cr,self.R),(ct,self.R),(cz,self.Z))]
        v2 = sum(v[:,0]**2 for v in vals)
        scale = 2/(1+v2)
        density = scale**2*sum((v[:,1:]**2).sum(1) for v in vals)
        angle = self.anchor+p@self.primary
        return p,angle,scale,density,vals

    def energy(self,x):
        p,angle,scale,density,vals = self.fields(x)
        primary = ((self.bare1d[1]+p@self.db)**2+
                   2*(self.bare1d[0]+p@self.rb).sin()**2)@self.weight
        boundary = sum((scale[:,-self.k:]*v[:,0,-self.k:])**2 for v in vals)
        secondary = (density@self.wt+boundary@self.external).sum()
        # Stereographic coordinates q=(scale-1,scale*v).
        c = (scale-1).reshape(9,self.n,self.k)
        w = angle.cos()[:,None]
        u = angle.sin()[None,:,None]*self.unit[:,None,:]
        a,z = u[0]*self.signs[0],u[1]*self.signs[0]
        b = torch.zeros_like(a)
        X,Y,Z = [(scale*v[:,0]).reshape(9,1,self.n,self.k)*self.signs[1:] for v in vals]
        for j in range(9):
            t,i,h,l = c[j],X[j],Y[j],Z[j]
            w,a,b,z = (w*t-a*i-b*h-z*l,w*i+a*t+b*l-z*h,
                       w*h+b*t+z*i-a*l,w*l+z*t+a*h-b*i)
        jac = (2/pi)*((self.dy@w)*(z@self.dm)-(w@self.dm)*(self.dy@z))
        coeff = (jac@self.project).permute(2,1,0)
        error = (self.h*coeff[0].sum(0)-self.expected).abs().max()
        mean = coeff.mean(2,keepdim=True)
        rel = coeff-mean
        em = (mean*(self.photon@mean)).sum()/(8*pi)
        massive = self.factor*(rel*(self.massive@rel)).sum()/(12*8*pi)
        return torch.stack([primary+secondary+em+massive,primary,secondary,em,massive,error])

    def prepare_graph(self):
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

    def allowed(self,x,held=False,fixed=False):
        y = x.copy()
        if fixed:
            y[:self.count] = 0
        if held:
            r = y[self.count:].reshape(9,-1)[:,:self.nr]
            r -= np.outer(r@self.probe,self.probe)
        return y

    def fit(self,start,held=False,fixed=False):
        def objective(x):
            a,b = self.compute(start+self.allowed(x,held,fixed))
            return a[0],self.allowed(b,held,fixed)
        result = minimize(objective,np.zeros(self.size),jac=True,method='L-BFGS-B',
                          options=dict(maxiter=350,gtol=1e-8,ftol=1e-15,maxcor=20))
        x = start+self.allowed(result.x,held,fixed)
        return x,self.compute(x)[0],np.max(abs(result.jac)),result.nit


def diagnostics(g,x):
    _,angle,_,density,vals = g.fields(tensor(x))
    E = density*g.wt
    total = E.sum()
    centres = E@g.zcoord/E.sum(1)
    vv = torch.stack([f[:,0] for f in vals],dim=1)
    qvec = 2*vv/(1+(vv**2).sum(1,keepdim=True))
    # Reference enters only in this post-fit diagnostic.
    F,_,H = g.core.sol(np.log(g.r))[:3]
    target = tensor((np.sin(H)[:,None,None]*np.stack([
        np.sqrt(1-g.mu**2),np.zeros(g.k),g.mu])[None,:,:]).transpose(1,0,2).reshape(3,-1))
    diff = (((qvec-target)**2*g.wt).sum()/(9*(target**2*g.wt).sum())).sqrt()
    return [float((E@g.inside).sum()/total),float(centres.abs().max()),
            float(torch.sqrt((E@g.radius.square()).sum()/total)),
            float(diff),float((angle-tensor(F)).abs().max()),
            float(qvec.norm(dim=1).amax(dim=1).min())]


def chart(profile,shells):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    r,_,_,target,*fields = np.array(profile).T
    fig,axes = plt.subplots(1,2,figsize=(10,4.2))
    for ax in axes:
        ax.spines[['top','right']].set_visible(False)
        ax.set_xlim(0,2.2)
        ax.grid(axis='y',color='#dfe6e9')
        ax.set_xlabel('Radius (model units)')
    a,b = axes
    a.plot(r,np.mean(fields,axis=0),color='#006e70',lw=2.3,label='Induced mean')
    a.plot(r[::4],target[::4],'o',ms=4,mfc='white',mec='#ad5122',label='Phase 333')
    a.set_title('Secondary fields from a zero start',loc='left',weight='bold')
    a.set_ylabel('Radial vector component')
    for name,color in [('held','#ad5122'),('released','#006e70')]:
        b.plot(r,shells[name],color=color,lw=2.3,label=name.capitalize())
    b.set_title('Effect of the off-centre constraint',loc='left',weight='bold')
    b.set_ylabel('Secondary gradient energy per unit radius')
    for ax in axes:
        ax.legend(frameon=False)
    fig.tight_layout(pad=1.5)
    fig.savefig(out/'induction.png',dpi=150)
    plt.close(fig)


def run():
    shells = {}
    data = inputs()
    results,tests,profile = [],[],[]
    for n,k,count,tail in [(181,32,8,False),(181,32,12,False),(181,32,16,False),
                            (301,48,16,False),(181,32,16,True),(301,48,16,True)]:
        g = Spatial(data,n,k,count,tail)
        blank = np.zeros(g.size)
        initial,grad = g.compute(blank)
        drive = g.allowed(grad,fixed=True)
        norms = np.linalg.norm(drive[count:].reshape(9,-1),axis=1)
        direction = -drive/np.linalg.norm(drive)
        eps = 1e-6
        fd = (g.compute(eps*direction)[0][0]-g.compute(-eps*direction)[0][0])/(2*eps)
        assert abs(fd-drive@direction)<1e-8 and min(norms)>0
        g.factor.fill_(0)
        null = g.allowed(g.compute(blank)[1],fixed=True)
        assert np.linalg.norm(null)<1e-10
        g.factor.fill_(1)
        tests.append([n,k,count,int(tail),g.size,initial[0],min(norms),max(norms),fd,
                      drive@direction,np.linalg.norm(null)])
        remote = blank.copy()
        remote[count:].reshape(9,-1)[:,:g.nr] = .014*g.probe
        noise = np.random.default_rng(337).normal(size=g.size)
        noise[:count] = 0
        noise *= .05/np.linalg.norm(noise)
        seeds = [('absent',blank),('fixed_primary',blank),('disturbed',noise),
                 ('displaced',remote),('held',remote)]
        for label,start in seeds:
            x,a,err,it = g.fit(start,held=label=='held',fixed=label=='fixed_primary')
            if label=='held':
                seeds.append(('released',x.copy()))
                np.testing.assert_allclose(x[count:].reshape(9,-1)[:,:g.nr]@g.probe,.014,atol=1e-8)
            diag = diagnostics(g,x)
            if label in ('held','released') and n==301 and tail:
                den = g.fields(tensor(x))[3].sum(0).cpu().numpy().reshape(n,k)
                shells[label] = g.r**2*(den@np.polynomial.legendre.leggauss(k)[1])/(16*pi)
            results.append([n,k,count,int(tail),label,g.compute(start)[0][0],*a,err,it,*diag])
            print(n,count,label,'%.9f %.2g %.2g'%(a[0],err,a[-1]),it,np.round(diag,6),flush=True)
            if label=='absent' and n==301 and tail:
                _,angle,_,_,vals = g.fields(tensor(x))
                V = np.stack([v[:,0].cpu().numpy() for v in vals],axis=1)
                vec = 2*V/(1+(V**2).sum(axis=1,keepdims=True))
                axis = np.stack([np.sqrt(1-g.mu**2),np.zeros(g.k),g.mu])
                radial = (vec.reshape(9,3,n,k)*axis[None,:,None,:]).sum(1)
                avg = radial@np.polynomial.legendre.leggauss(k)[1]/2
                F,_,H = g.core.sol(np.log(g.r))[:3]
                profile = list(zip(g.r,angle.cpu().numpy(),F,np.sin(H),*avg))
    save(out,'response','n k widths tail variables start_mass min_drive max_drive finite_difference derivative no_massive',tests)
    save(out,'profile','radius primary predicted_primary predicted_vector '+' '.join('X'+str(i) for i in range(2,11)),profile)
    save(out,'shells','radius held released',zip(g.r,shells['held'],shells['released']))
    chart(profile,shells)
    save(out,'relaxation','n k widths tail preparation initial mass primary secondary photon massive degree_error gradient iterations inside max_center rms_radius relative_vector_error primary_error weakest_peak',results)
    assert max(r[11] for r in results)<1e-6 and max(r[12] for r in results)<1e-6
    for block in np.array_split(np.array([r[6] for r in results]),len(tests)):
        np.testing.assert_allclose(block[[2,3,5]],block[0],atol=1e-8)
        assert block[0]<block[1]<.15609 and block[0]<block[4]


if __name__=='__main__':
    run()
