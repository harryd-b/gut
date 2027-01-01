"""Nested modular clocks for canonical fluctuations of the neutral profiles."""
import numpy as np
from scipy.linalg import block_diag, expm
from phase338 import S, signs, neutral, solve, step, save, prior

out = prior.parent/'phase339'
out.mkdir(exist_ok=True)
_,_,vt = np.linalg.svd(S,full_matrices=True)
U,H = vt[:6].T,vt[6:].T
P = U@U.T
assert np.linalg.matrix_rank(S)==6
np.testing.assert_allclose(S@P,S,atol=1e-13)
E = np.eye(10)
radii = np.unique(np.r_[np.geomspace(.1,2.,31),.4])
times = np.linspace(0,4*np.pi/np.log(3),241)


def unit(x):
    return x/np.linalg.norm(x)


def probes():
    primary = unit(P[:,0])
    secondary = unit(P[:,1])
    other = unit(secondary-primary*(primary@secondary))
    return dict(primary=primary,secondary=secondary,orthogonal=other)


def profiles():
    lo,hi,tol = 5e-5,80,5e-8
    bare = solve(0.,lo,hi,tol)
    for k,core in neutral(lo,hi,tol):
        bare = step(0.,k,lo,hi,tol,bare)
        for label,sol in [('bare',bare),('combined',core)]:
            for r in radii:
                a = sol.sol(np.log([r,2*r]))
                f,g = np.zeros((2,10)),np.zeros((2,10))
                f[:,0],g[:,0] = a[:2]
                if label=='combined':
                    f[:,1:] = a[2,:,None]*signs[1:]
                    g[:,1:] = a[3,:,None]*signs[1:]
                lapse = np.exp(a[-1,0])*np.sqrt(1-a[-2,0])
                yield k,label,r,lapse,f.ravel(),g.ravel()


def prepare(g,nu,width,kind):
    # A classical random displacement of a full-rank product Gaussian.
    noise = np.outer(g,g)
    if kind=='independent':
        noise = np.diag(g*g)
    if kind=='separate':
        noise = block_diag(noise[:10,:10],noise[10:,10:])
    if kind=='pinched':
        # Delete visible-hidden and core-exterior correlations only.
        a = noise[:10,:10]
        noise = block_diag(P@a@P+(E-P)@a@(E-P),noise[10:,10:])
    return nu*np.eye(20)+width**2*noise


class Clock:
    def __init__(self,X,nu):
        self.X = X
        self.x,self.V = np.linalg.eigh(X)
        self.nu = nu
        symplectic = np.sqrt(nu*self.x)
        assert min(symplectic)>.5
        self.freq = 2*np.arctanh(.5/symplectic)
        self.squeeze = np.sqrt(self.x/nu)
        self.qq = (self.V*(self.freq/self.squeeze))@self.V.T
        self.pp = (self.V*(self.freq*self.squeeze))@self.V.T
        self.L = np.block([[0*X,self.pp],[-self.qq,0*X]])
        cov = block_diag(X,nu*np.eye(len(X)))
        assert np.max(abs(self.L@cov+cov@self.L.T))<1e-11

    def observe(self,b):
        weights = (self.V.T@b)**2*self.x/(b@self.X@b)
        np.testing.assert_allclose(weights.sum(),1,atol=1e-12)
        rate = np.sqrt(weights@self.freq**2)
        shape = (weights@self.freq**4)/rate**4-1
        return rate,shape,weights

    def corr(self,weights,t):
        return np.cos(np.outer(t,self.freq))@weights

    def kick(self,impulse,read,t):
        # Position response to a momentum impulse.
        amplitude = (impulse@self.V)*(read@self.V)*self.squeeze
        return np.sin(np.outer(t,self.freq))@amplitude


def nested(X,nu):
    core = X[:10,:10]
    return Clock(X,nu),Clock(core,nu),Clock(U.T@core@U,nu)


def compare(X,nu,details=False):
    clocks = nested(X,nu)
    maps = (np.vstack([U,np.zeros_like(U)]),U,np.eye(6))
    embeddings = [block_diag(m,m) for m in maps]
    rates = {}
    curves = {}
    for name,b in probes().items():
        info = [c.observe(m@U.T@b) for c,m in zip(clocks,maps)]
        rates[name] = np.array([a[0] for a in info])
        if details:
            curves[name] = [c.corr(a[2],times) for c,a in zip(clocks,info)]
            # Force equality of initial curvature. A remaining shape error
            # cannot be removed by any constant rescaling.
            for c,a in zip(clocks[:2],info[:2]):
                curves[name].append(c.corr(a[2],times*info[2][0]/a[0]))
    tests = []
    for c,m in zip(clocks[:2],embeddings[:2]):
        # On observables with coefficient column b the generator is L.T.
        full = c.L.T@m
        target = m@clocks[2].L.T
        scale = np.sum(full*target)/np.sum(target*target)
        leak = np.linalg.norm(full-m@(m.T@full))/np.linalg.norm(full)
        mismatch = np.linalg.norm(full-scale*target)/np.linalg.norm(full)
        tests.append([scale,leak,mismatch])
    if details:
        for clock,m in zip(clocks,maps):
            impulse = m@U.T@probes()['primary']
            initial = np.r_[np.zeros(len(impulse)),impulse]
            direct = expm(.73*clock.L)@initial
            np.testing.assert_allclose(impulse@direct[:len(impulse)],
                 clock.kick(impulse,impulse,[.73])[0],atol=1e-12)
    return rates,tests,curves


def scan():
    rows,summary,curve,impulses = [],[],[],[]
    for k,label,r,lapse,f,g in profiles():
        baseline = (k==0 and r==.4)
        cases = [('shared',1.,.25)]
        if baseline:
            cases += [('shared',1.,0.),('shared',1.,.5),('shared',.65,.25),
                      ('shared',2.,.25),('independent',1.,.25),
                      ('separate',1.,.25),('pinched',1.,.25)]
        for kind,nu,width in cases:
            X = prepare(g,nu,width,kind)
            rates,tests,curves = compare(X,nu,baseline)
            j,i,v = rates['primary']
            if (kind,nu,width)==cases[0]:
                rows.append([k,label,r,lapse,j,i,v,v/i,v/j,*tests[0],*tests[1]])
            if not baseline:
                continue
            if kind in ('pinched',) or width==0:
                assert np.max(np.abs(np.array(tests)-[1,0,0]))<1e-12
            key = [label,kind,nu,width]
            for name,(j,i,v) in rates.items():
                cj,ci,cv,aj,ai = curves[name]
                summary.append([*key,name,j,i,v,v/i,v/j,*tests[0],*tests[1],
                                max(abs(aj-cv)),max(abs(ai-cv))])
                if name=='primary' and (kind,nu,width)==cases[0]:
                    curve.extend([label,*row] for row in zip(times,cj,ci,cv,aj,ai))
            if label=='bare' and (kind,nu,width)==cases[0]:
                impulses = kick_controls(X,nu,g,width)
    save(out,'shells','gravity state radius lapse joint internal visible v_over_i v_over_j joint_scale joint_leak joint_residual internal_scale internal_leak internal_residual',rows)
    save(out,'controls','state kind nu width probe joint internal visible v_over_i v_over_j joint_scale joint_leak joint_residual internal_scale internal_leak internal_residual joint_shape_error internal_shape_error',summary)
    save(out,'correlations','state s joint internal visible joint_matched internal_matched',curve)
    save(out,'kick','case s primary secondary visible_cross',impulses)


def kick_controls(X,nu,g,width):
    result = []
    # The unperturbed secondary means vanish throughout. The readout control
    # supplies correlations explicitly without importing a secondary profile.
    q = np.r_[E[0],np.zeros(10)]
    b = np.r_[E[1],np.zeros(10)]
    G = S.T@S/12
    coupled = np.concatenate([a*(G@E[0]) for a in g[::10]])
    for name,cov in [('bare',X),('readout',prepare(coupled,nu,width,'shared')),
                     ('off',nu*np.eye(20))]:
        joint,core,visible = nested(cov,nu)
        primary = joint.kick(q,q,times)
        secondary = joint.kick(q,b,times)
        cross = visible.kick(U.T@E[0],U.T@E[1],times)
        if name!='readout':
            assert max(abs(secondary))<1e-12
        result.extend([name,*row] for row in zip(times,primary,secondary,cross))
    return result


def entangled():
    # Pair each visible oscillator with one exterior oscillator. The other
    # modes factor out. Keep both local covariances identical for all squeezes.
    local = 1.5
    gap = lambda v: 2*np.arctanh(.5/v)
    visible = gap(local)
    rows,plot = [],[]
    J = np.kron(np.array([[0.,1.],[-1.,0.]]),np.eye(2))
    for a in (0.,.2,.4,.5,.6,.7):
        T = np.array([[np.cosh(a),np.sinh(a)],[np.sinh(a),np.cosh(a)]])
        W = block_diag(T,np.linalg.inv(T))
        nu = local/np.cosh(2*a)
        assert nu>.5
        cov = nu*W@W.T
        np.testing.assert_allclose(cov[::2,::2],local*np.eye(2),atol=1e-12)
        rate = gap(nu)
        L = W@(rate*J)@np.linalg.inv(W)
        phase = np.linspace(0,2*np.pi,121)
        flow = np.array([expm(L*t/rate) for t in phase])
        correlation = (flow@cov)[:,0,0]/local
        response = flow[:,0,2]
        np.testing.assert_allclose(correlation,np.cos(phase),atol=1e-12)
        np.testing.assert_allclose(response,np.cosh(2*a)*np.sin(phase),atol=1e-12)
        # Partial transpose reverses exterior momentum. Check uncertainty.
        flip = np.diag([1,1,1,-1])
        pt = np.linalg.eigvalsh(flip@cov@flip+0.5j*J)[0]
        rows.append([a,nu,pt,visible,rate,visible/rate,max(response),max(abs(flow[:,0,3]))])
        if a==.6:
            plot = list(zip(phase,correlation,np.cos(phase),response,np.sin(phase)))
    save(out,'pairs','squeeze nu pt_min visible joint ratio impulse_gain exterior_mix',rows)
    save(out,'matched','phase joint_corr visible_corr joint_response visible_response',plot)


def chart():
    import matplotlib.pyplot as plt
    read = lambda name: np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    data = read('matched')
    shells = read('shells')
    shells = shells[(shells['state']=='combined')&(shells['gravity']==.1)]
    fig,ax = plt.subplots(1,3,figsize=(13,4.2))
    for i,(key,title) in enumerate([('corr','Clock signals coincide'),('response','Impulse responses differ')]):
        for scope,label,color,ls in [('joint','Joint','#186a73','-'),('visible','Visible','#aa4620','--')]:
            ax[i].plot(data['phase']/(2*np.pi),data[scope+'_'+key],ls,color=color,label=label,lw=2.4)
        ax[i].set(title=title,xlabel='Cycles after rate matching',ylim=(-2,2))
    ax[0].set_ylabel('Normalised position correlation')
    ax[1].set_ylabel('Position per unit momentum kick')
    ax[2].plot(shells['radius'],shells['v_over_j'],color='#186a73',label='Modular rate ratio')
    ax[2].plot(shells['radius'],shells['lapse'],color='#aa4620',label='Metric lapse')
    ax[2].set(title='Neutral core at gravity 0.10',xlabel='Radius in model units',ylabel='Rate ratio or lapse',ylim=(.6,1.04))
    for panel in ax:
        panel.grid(axis='y',color='#e4e6eb')
        panel.spines[['top','right']].set_visible(False)
        panel.legend(frameon=False,fontsize=9,loc='lower right' if panel==ax[2] else 'upper right')
    fig.tight_layout(pad=1.6)
    fig.savefig(out/'clocks.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    scan()
    entangled()
    chart()
