"""Classical vacuum and modular controls. Separate core and charge comparisons."""
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from phase161 import save
from phase235_core import A,L
from phase208_modes import symbols,kernel
from phase322 import Slice,angular,tetra,backgrounds

pi = np.pi
out = Path(__file__).resolve().parents[1]/'data'/'phase323'


def minimum(spline):
    x = spline.derivative().roots(extrapolate=False)
    assert len(x)>0
    z = x[np.argmin(spline(x))]
    assert spline(z)<min(spline(spline.x[[0,-1]]))
    return float(spline(z)),float(z)


def cores():
    rows,thresholds,transfers = [],[],[]
    old = np.genfromtxt(out.parent/'phase322/comparison.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    gaps = [0,.01,.02,.025,.05,.1,.25,.5,1.,2.,4.]
    for n,h,l,count in [(40,.04,12,49),(72,.02,24,97)]:
        G,P = angular(tetra,n,l,True)
        y = np.linspace(-2,2,count)
        for label,j in backgrounds.items():
            op = Slice(j,h,l)
            # At a fixed radius the constrained velocity minimum is quadratic in I.
            # Sample three values, verify interpolation, then add m^2 times the potential.
            splines = []
            for axis in (1,-1):
                g = np.diag([axis,1])
                p = np.diag([1,1,axis])
                ang = (g@G@g,p@P@p)
                tab = []
                for i,z in enumerate(y):
                    R = np.exp(z)
                    energies = [op.trial(R,ang,I,.5)[0] for I in (-.5,0.,.5)]
                    a,b,c = energies
                    linear,quadratic = c-a,2*(a+c-2*b)
                    if i%16==0:
                        t = .19
                        np.testing.assert_allclose(op.trial(R,ang,t,.5)[0],b+t*linear+t*t*quadratic,rtol=1e-10)
                    s = 1/np.cosh(2.5*(op.y-z))
                    potential = G[0,0]*h*np.sum(op.r**3*s*s*op.N/np.sqrt(op.f))/(8*pi)
                    tab.append([b,linear,quadratic,potential])
                splines.append(np.array(tab).T)
            def best(I,m):
                vals = []
                for axis,(b,c,d,V) in zip((1,-1),splines):
                    E,z = minimum(CubicSpline(y,b+c*I+d*I**2+m*m*V))
                    deriv = CubicSpline(y,c+2*I*d)(z)
                    vals.append((E,axis,np.exp(z),float(deriv)))
                return min(vals)
            def margins(m):
                E,_,_,slope = best(-.5,m)
                return best(.5,m)[0]+m-E, slope+m, m-E
            for m in gaps:
                E,axis,R,dE = best(-.5,m)
                U,flip,S,_ = best(.5,m)
                full,small,_ = margins(m)
                assert abs((best(-.5+1e-6,m)[0]-E)/1e-6-dE)<.001
                rows.append([n,label,m,axis,R,E,flip,S,U,full,small])
                for delta in (-2,-1,.01,.25,.5,.75,1,2):
                    to = best(-.5+delta,m)[0]
                    transfers.append([n,label,m,delta,int(delta==int(delta)),to,to+abs(delta)*m-E])
                if m==0:
                    ref = old[(old['n']==n)&(old['shape']=='vertex')&(old['background']==label)][0]
                    np.testing.assert_allclose([E,U],[ref['charged'],ref['neutral']],rtol=1e-5)
                if n==72:
                    print(label,m,round(full,6),round(small,6),flush=True)
            for i,channel in enumerate(('unit','local','shell_vs_core')):
                for x,z in zip(gaps,gaps[1:]):
                    if margins(x)[i]*margins(z)[i]<0:
                        root = brentq(lambda m:margins(m)[i],x,z)
                        thresholds.append([n,label,channel,x,z,root])
    save(out,'cores','n background mass axis R charged partner_axis partner_R neutral unit_cost local_slope',rows)
    save(out,'thresholds','n background channel left right root',thresholds)
    save(out,'transfers','n background mass delta integer core_after cost',transfers)
    low,high = np.split(np.array([r[-2:] for r in rows]),2)
    print('max mesh change',np.max(abs(low-high),axis=0))
    np.testing.assert_allclose(low,high,atol=.001,rtol=.001)
    roots = np.array([r[-1] for r in thresholds])
    np.testing.assert_allclose(*np.split(roots,2),rtol=.002)
    assert min(r[-1] for r in transfers if r[4] and r[2]>=.025)>0


def graph():
    rows = []
    rng = np.random.default_rng(323)
    for label in ('original','random','strong','weak'):
        z = rng.uniform(.25,2,A.shape)
        mat = A*(z+z.T)/2
        M = {'original':L,'random':np.diag(mat.sum(axis=1))-mat,
             'strong':1e4*L,'weak':.0001*L}[label]
        for m in (0.,.1):
            w,v = np.linalg.eigh(M+np.eye(len(A))*m*m)
            overlap = abs(v.sum(axis=0))/np.sqrt(len(A))
            assert abs(w[0]-m*m)<1e-9 and abs(overlap[0]-1)<1e-10
            assert w[1]>m*m
            rows.extend([label,m,i,value,overlap[i]] for i,value in enumerate(w))
    save(out,'graph','edges mass branch k0_squared common_overlap',rows)


def shells():
    rows = []
    for n in (2001,4001):
        x = np.linspace(1.,2.,n)
        u = pi*(x-1)
        h = np.sin(u)**4
        dh = 4*pi*np.sin(u)**3*np.cos(u)
        for copies in (1,len(A)):
            for m,quartic in ((0.,0.),(0.,10.),(.1,10.)):
                for R in 10.**np.arange(1,7):
                    # Inertia ~R for the gapless trial and tends to 1/m otherwise.
                    amp = (4*pi/(copies*R**3*np.hypot(m,1/R)*simpson(x*x*h*h,x=x)))**.5
                    density = copies*R**3*x*x*np.sin(amp*h)**2/(4*pi)
                    inertia = simpson(density,x=x)
                    q = -cumulative_simpson(density,x=x,initial=0)/inertia
                    assert abs(q[-1]+1)<1e-10
                    gradient = copies*R*amp**2*simpson(x*x*dh*dh,x=x)/(8*pi)
                    electro = (simpson(q*q/x**2,x=x)+.5)/(8*pi*R)
                    nonlinear = quartic*simpson(density*np.sin(amp*h)**2,x=x)/4
                    matter = .5/inertia+.5*m*m*inertia
                    energy = gradient+electro+nonlinear+matter
                    assert energy>=m
                    rows.append([n,copies,m,quartic,R,q[-1],gradient,electro,nonlinear,matter,energy])
    a,b = np.split(np.array(rows),2)
    np.testing.assert_allclose(a[:,-1],b[:,-1],rtol=1e-8)
    save(out,'shells','nodes copies mass quartic R charge gradient electric nonlinear phase_and_mass total',rows)


def gaussian():
    # Two equal real oscillators form an SO(2) doublet. P=2, onsite Q=1.
    rows = []
    for n in (24,48,96):
        x = 4*np.sin(pi*(np.arange(n)+.5)/n)**2
        lam = (x[:,None,None]+x[None,:,None]+x[None,None,:]).ravel()
        for c in (.30,.32):
            for gap in (0.,.08,.15):
                def covariance(h):
                    w = np.sqrt(gap**2+c*c*lam+h*lam**2)
                    return 1/(8*np.tanh(.5*w)**2)
                h = brentq(lambda h:covariance(h).mean()-1,0.,10.,xtol=1e-14)
                Q = covariance(h)
                nu = np.sqrt(2*Q)
                w = 2*np.arctanh(.5/nu)
                error = np.max(abs(w*w-(gap**2+c*c*lam+h*lam**2)))
                assert nu.min()>.5 and error<1e-8 and abs(Q.mean()-1)<1e-10
                rows.append([n,c,gap,h,Q.mean(),nu.min(),w.min(),error])
    save(out,'modular','side speed continuum_gap higher_gradient onsite_Q min_nu lowest_resolved reconstruction_error',rows)


def propagation():
    rows = []
    for axis in (np.array([0.,0.,1.]),np.array([.36,.48,.8])):
        for k in (.01,.1,1.,10.):
            for ratio in (1.,1.25):
                for name,M,G,R,target in symbols(axis,ratio):
                    Q = kernel(np.vstack([k*k*M,G.T]))
                    weights = np.sort(np.angle(np.linalg.eigvals(Q.T@R@Q))/.61)
                    np.testing.assert_allclose(weights,target if ratio==1 else [],atol=1e-9)
                    rows.append([axis[2],k,k*ratio,name,len(weights),' '.join(str(round(v)) for v in weights)])
    save(out,'waves','axis_z k omega field physical weights',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    def read(name):
        return np.genfromtxt(out/(name+'.csv'),delimiter=',',names=True,dtype=None,encoding='utf8')
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    s = read('shells')
    for mass,color in [(0.,'#007669'),(.1,'#ad4822')]:
        r = s[(s['nodes']==4001)&(s['copies']==12)&(s['mass']==mass)&(s['quartic']==10)]
        a.loglog(r['R'],r['total'],'o-',label=f'Input gap {mass:g}',color=color)
    a.set(xlabel='Shell radius',ylabel='Energy at unit charge',title='Common wave across 12 fields')
    a.legend()
    t = read('thresholds')
    for channel,color,label in [('unit','#007669','Whole unit'),('local','#ad4822','Infinitesimal')]:
        r = t[(t['n']==72)&(t['channel']==channel)]
        b.semilogy(np.arange(len(r)),r['root'],'o',label=label,color=color,ms=8)
    b.set(xlim=(-.5,3.5),ylim=(.006,6),xticks=range(4),xticklabels=['Flat','Static','+ twist','− twist'],
          ylabel='Input gap at crossing',title='When does charge loss cost energy?')
    b.legend(loc='center right')
    for ax in (a,b):
        ax.grid(alpha=.22)
    fig.savefig(out/'vacuum.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    graph()
    shells()
    gaussian()
    propagation()
    cores()
    plot()
