"""Shared axis, harmonic restriction and the cost of spatially split charge."""
from itertools import product
from math import gcd
from functools import reduce
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, quad
from scipy.optimize import brentq
from scipy.special import roots_legendre
from phase161 import save, charge
from phase235_core import L
from phase282gravity import solve, step, record
from phase284stability import hessian
from phase294rotation import solve as rotate

out = Path(__file__).resolve().parents[1]/'data'/'phase331'
out.mkdir(exist_ok=True,parents=True)
pi = np.pi
f = 1/(4*pi)


def sheets():
    signs = np.column_stack([np.ones(2048,int),np.array(list(product([1,-1],repeat=11)))])
    lap = signs@L
    good = np.all(lap==lap[:,0,None]*signs,axis=1)
    modes = signs[good]
    rows = []
    for name,B in [('axis',signs),('axis_eigen',modes)]:
        sums,counts = np.unique(B.sum(axis=1),return_counts=True)
        for total,count in zip(sums,counts):
            rows.append([name,total,count,total/12,reduce(gcd,sums)/12,np.linalg.matrix_rank(B)])
    # Non-collinear frames are allowed for this counterexample only.
    frames = np.array([a*b*c for a,b,c in product(modes[1:],repeat=3)])
    sums,counts = np.unique(frames.sum(axis=1),return_counts=True)
    for total,count in zip(sums,counts):
        rows.append(['diagonal_eight',total,count,total/12,reduce(gcd,sums)/12,np.linalg.matrix_rank(frames)])
    assert len(modes)==11 and np.linalg.matrix_rank(modes)==7
    assert set(modes.sum(axis=1))=={0,12} and 4 in sums
    old = np.genfromtxt(out.parent/'phase329/signs.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    assert set(old['pattern'])=={''.join('+' if x>0 else '-' for x in v) for v in modes}
    save(out,'sheets','constraint sum_degree sheets mean generator rank',rows)
    # Construct exact integer dependencies using only small coefficients.
    seen = {}
    for coeff in product([0,1],repeat=10):
        key = tuple(np.array(coeff)@modes[1:])
        if key in seen:
            diff = np.subtract(coeff,seen[key])
            assert not np.any(diff@modes[1:]) and diff.any()
            save(out,'kernel','sheet sign_vector coefficient',
                 [[i+1,''.join('+' if x>0 else '-' for x in v),d]
                  for i,(v,d) in enumerate(zip(modes[1:],diff))])
            break
        seen[key] = coeff
    else:
        raise AssertionError('missing kernel witness')


def cap(t):
    return (t-.5*np.sin(2*t))/pi


def tube():
    # Coordinates (theta,rho,phi); azimuthal symmetry permits phi=0.
    rows = []
    for n in (48,96):
        z,w = roots_legendre(n)
        x = (z+1)/2
        a = pi*(1-1.5*x+.5*x**3)
        da = 1.5*pi*(x*x-1)
        h,l = np.cos(a),np.sin(a)
        for q in (1/12,1/6,1/3,.5,2/3):
            theta = brentq(lambda t:cap(t)-q,0,pi)
            def fields(t):
                s,c = np.sin(t),np.cos(t)
                zero = x*0
                U = np.stack([c*c+s*s*h,s*l,zero,s*c*(1-h)],axis=1)
                dt = np.stack([-2*s*c*(1-h),c*l,zero,(c*c-s*s)*(1-h)],axis=1)
                dr = np.stack([-s*s*l,s*h,zero,s*c*l],axis=1)*da[:,None]
                dp = np.stack([zero,zero,s*l,zero],axis=1)
                return U,dt,dr,dp
            def integrate(t0,t1):
                vals = []
                for t in (t0+t1+(t1-t0)*z)/2:
                    mat = np.stack(fields(t),axis=-1)
                    vals.append(w@np.linalg.det(mat)/2)
                return (t1-t0)*(w@vals)/(2*pi)
            first,second = integrate(0,theta),integrate(theta,pi)
            if first<0:
                first,second = -first,-second
            np.testing.assert_allclose([first,second],[q,1-q],atol=2.e-11)
            U,dt,dr,dp = fields(theta)
            density = x*(dr**2).sum(axis=1)+(dp**2).sum(axis=1)/x
            slope = pi*f*f*(w@density)/2
            floor = 4*pi*f*f*min(q,1-q)
            assert slope>=floor
            rows.append([n,q,theta,first,second,floor,slope])
    save(out,'tube','order fraction theta left right lower trial',rows)
    avg = quad(lambda t:(1-cap(t))/(2*pi*pi),0,pi)[0]
    assert np.isclose(avg,1/(4*pi))


def soften():
    # One excited site, eleven at vacuum. Use unscreened Coulomb as an upper bound.
    x = np.linspace(0,1,4001)
    F = pi*(1-1.5*x+.5*x**3)
    dF = 1.5*pi*(x*x-1)
    s = np.sin(F)
    q = charge(F)
    a = simpson(x*x*dF*dF+2*s*s,x=x)/(8*pi*12)
    b = (simpson(np.divide(q,x,out=np.zeros_like(x),where=x>0)**2,x=x)+1)/(8*pi*12)
    c = 6*simpson(x*x*(1-np.cos(F))**2,x=x)/(8*pi*12)
    # ||v||^2 ||Lv||^2 - (v.Lv)^2 = 6 sin^4 F on this configuration.
    penalty = c+6*simpson(x*x*s**4,x=x)/(8*pi*12)
    rows = []
    for lam in (0.,1.,1.e2,1.e4,1.e6,1.e8):
        d = c/8+lam*penalty
        R = np.sqrt(2*b/(a+np.sqrt(a*a+12*d*b)))
        rows.append([lam,R,a*R,b/R,d*R**3,a*R+b/R+d*R**3])
    save(out,'soft','penalty radius gradient electric_upper local trial_upper',rows)

def gravity():
    rows = []
    for lo,hi,n,tol in [(1e-4,40,1000,2e-7),(5e-5,80,2400,2e-8)]:
        for s in (0.,1.):
            sol = solve(s,lo,hi,tol)
            for k in (.05,.10):
                sol = step(s,k,lo,hi,tol,sol)
                a = record(s,k,lo,hi,sol)
                h = hessian(None,hi,n,True,sol.sol,k,rate=0.,share=s)
                rot = rotate(100*s,k,2*n,hi,profile=sol.sol)
                y = np.linspace(np.log(lo),np.log(hi),10001)
                F,u,V,t,C,logA = sol.sol(y)
                lapse = np.exp(logA)*np.sqrt(1-C)
                length = simpson(np.exp(y)/np.sqrt(1-C),x=y)
                assert min(lapse)>0 and h>0 and abs(a['degree']-1)<1.e-6
                rows.append([hi,s,k,a['massRatio'],a['half'],a['center'],min(lapse),
                             length,h,rot['inertia'],rot['central'],rot['balance'],
                             min(lapse)/(12*pi)])
    ref = np.genfromtxt(out.parent/'phase330/cores.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    for row in rows:
        hi,s,k = row[:3]
        name = 'whole' if s else 'neutral'
        r = ref[(ref['outer']==hi)&(ref['gravity']==k)&(ref['label']==name)][0]
        np.testing.assert_allclose(row[3:6],[r['mass'],r['r_plus'],r['clock']],rtol=2.e-6)
    a,b = np.split(np.array(rows),2)
    np.testing.assert_allclose(a[:,3:7],b[:,3:7],rtol=.0002)
    np.testing.assert_allclose(a[:,8:10],b[:,8:10],rtol=.01)
    save(out,'cores','outer charge gravity mass radius center min_lapse proper_radius radial inertia drag balance third_floor',rows)
    save(out,'couplings','g alpha charged_mass neutral_mass ratio clock',
         [[g,g*g/(4*pi),g*b[-1,3],b[1,3],b[1,3]/(g*b[-1,3]),b[-1,5]] for g in (.5,1.,2.)])


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    read = lambda name:np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',')
    tube_data = read('tube')
    tt = tube_data[(tube_data['order']==96)&np.isclose(tube_data['fraction'],1/3)][0]
    fig,(a,b) = plt.subplots(1,2,figsize=(10.7,4.2),layout='constrained')
    d = np.linspace(0,8,601)
    smooth = lambda u: (1-np.cos(pi*np.clip(u,0,1)))/2
    theta = tt['theta']*smooth(d-1)+(pi-tt['theta'])*smooth(d-6)
    a.plot(d,cap(theta),color='#166787',lw=2.8)
    a.axvspan(2,6,color='#e7b359',alpha=.24)
    a.text(4,.48,'One-third plateau',ha='center',color='#71451a')
    a.set(xlabel='Position along the axis',ylabel='Cumulative charge',title='One unit in two regions',
          yticks=[0,1/3,2/3,1],yticklabels=['0','1/3','2/3','1'])
    b.plot(d,tt['trial']*d,color='#166787',label='Trial bridge')
    b.plot(d,tt['lower']*d,color='#a54520',label='Lower bound')
    b.fill_between(d,d*tt['lower'],d*tt['trial'],alpha=.12,color='#166787')
    b.set(xlabel='Length of one-third plateau',ylabel='Gradient energy in bridge',
          title='Exact harmonic restriction',xlim=(0,8),ylim=(0,.8))
    b.legend()
    for ax in (a,b):
        ax.grid(alpha=.2)
        ax.spines[['top','right']].set_visible(False)
    fig.savefig(out/'bridge.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    sheets()
    tube()
    soften()
    gravity()
    plot()
