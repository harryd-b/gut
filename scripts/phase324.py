"""One-ended Gauss constraints and charged trial bounds. Run from repo root."""
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, cumulative_simpson, quad
from scipy.special import betaincc, betaln, expit
from scipy.optimize import minimize_scalar
from phase161 import save
from phase322 import geometry, backgrounds

out = Path(__file__).resolve().parents[1]/'data'/'phase324'
pi = np.pi
stiffness = 1/(4*pi)


def flux():
    rows = []
    for n in (1001, 2001):
        r = np.linspace(1., 2., n)
        x = pi*(r-1)
        h = np.sin(x)**4
        for label,j in backgrounds.items():
            f,N,w = geometry(r,j)
            for name,b,sign in [('shell',0,1),('fold',0,0),('core',1,1),
                                ('mirror',-1,1),('conjugate',-1,-1)]:
                # A meridian, a retraced hedgehog, or a full hedgehog.
                if b:
                    F = pi*(1-3*(r-1)**2+2*(r-1)**3)
                    dF = -6*pi*(r-1)*(2-r)
                else:
                    F = (.25 if name=='shell' else pi)*h
                    dF = (.25 if name=='shell' else pi)*4*pi*np.sin(x)**3*np.cos(x)
                orient = 0 if name=='shell' else (b or 1)
                degree = -orient*2/pi*np.sin(F)**2*dF
                proper = 4*pi*r*r/np.sqrt(f)
                inertia = stiffness**2*proper*np.sin(F)**2*(1 if name=='shell' else 2/3)
                I = sign*(1 if name=='shell' else .5)
                rate = I/simpson(inertia,x=r)
                # Mechanical rate is normal to the slice. Recover it from coordinate data.
                dt = N*rate-w*orient
                rotation = inertia*(dt+w*orient)/N
                for source,g,a in [('free',0,0),('degree',1,0),('rescaled',.37,0),
                                   ('rotation',0,1),('mixed',1/6,1)]:
                    rho = (g*degree+a*rotation)/proper
                    q = cumulative_simpson(proper*rho,x=r,initial=0)
                    assert abs(q[-1]-(g*b+a*I))<1e-8
                    if source=='degree' and name=='fold':
                        assert abs(q[n//2]+1)<1e-8
                    rows.append([n,label,name,b,I,rate,source,q[n//2],q[-1]])
    save(out,'flux','nodes metric data B I normal_rate source mid_flux outer_flux',rows)


def clocks():
    rows = []
    for label,j in {**backgrounds,'fast':1.}.items():
        def margin(y):
            r = np.exp(y)
            f,N,w = geometry(r,j)
            return N-r*abs(w)
        y = np.linspace(-18,18,3601)
        k = np.argmin(margin(y))
        opt = minimize_scalar(margin,bounds=(y[max(0,k-1)],y[min(k+1,len(y)-1)]),
                              method='bounded')
        floor = min(opt.fun,geometry(0.,j)[1],1.)
        assert (floor>0)==(label!='fast')
        rows.append([label,floor,floor/8 if floor>0 else None])
    save(out,'clocks','metric min_lapse_less_shift estimated_unit_bound',rows)


def bounds():
    rows = []
    for p in (0,1,10,100,10000,1000000):
        # t=sin^2(F/2) has beta(3/2,p+3/2) law. Integrate in log radius.
        def moment(y):
            t = expit(-2*y)
            logpdf = np.log(2)-betaln(1.5,p+1.5)+1.5*np.log(t)+(p+1.5)*np.log1p(-t)
            return 2*np.arctan(np.exp(-y))*np.exp(logpdf)
        mean = quad(moment,-14,24,points=[0,.5*np.log1p(p)+1],epsabs=1e-12)[0]
        if p==0:
            np.testing.assert_allclose(mean,pi/2)
        for n in (3001,6001):
            y = np.linspace(-30.,30.,n)
            x = np.exp(y)
            q = betaincc(1.5,p+1.5,expit(-2*y))
            gradient = 12*x**3/(1+x*x)**2
            field = q*q/x
            a = simpson(gradient,x=y)/(8*pi)
            c = simpson(field,x=y)/(8*pi)
            assert 8*pi*c <= np.sqrt(1.5/(p+.5))
            np.testing.assert_allclose(a,3/8,rtol=1e-10)
            R = np.sqrt(c/a)
            for label,j in backgrounds.items():
                f,N,_ = geometry(R*x,j)
                sigma = R*simpson(gradient*(f+2)/3*N/np.sqrt(f),x=y)/(8*pi)
                electric = simpson(field*N/np.sqrt(f),x=y)/(8*pi*R)
                if label=='flat':
                    np.testing.assert_allclose(sigma,electric)
                    assert sigma+electric>stiffness*mean
                rows.append([p,n,label,mean*stiffness,R,sigma,electric,sigma+electric])
    for i in range(0,len(rows),8):
        for a,b in zip(rows[i:i+4],rows[i+4:i+8]):
            np.testing.assert_allclose(a[4:],b[4:],rtol=1e-8)
    save(out,'bounds','p nodes metric flat_floor radius sigma electric trial',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    table = np.genfromtxt(out/'bounds.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    flat = table[(table['nodes']==6001)&(table['metric']=='flat')]
    fig,(left,right) = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    r = np.logspace(-3,3,601)
    for row,color in zip(flat[[0,3,5]],['#204b77','#a84926','#00756a']):
        t = 1/(1+(r/row['radius'])**2)
        left.semilogx(r,betaincc(1.5,row['p']+1.5,t),color=color,label=f"p = {row['p']:,}")
    left.set(title='One unit of flux in every model',xlabel='Radius',ylabel='Enclosed flux')
    right.loglog(1+flat['p'],flat['trial'],'o-',label='Trial energy',color='#204b77')
    right.loglog(1+flat['p'],flat['flat_floor'],'s--',label='Lower bound',color='#00756a')
    right.set(title='Bounds on the flat-space infimum',xlabel='Current weight parameter 1 + p',ylabel='Energy in model units')
    for ax in (left,right):
        ax.grid(alpha=.2)
        ax.legend()
    fig.savefig(out/'flux.png',dpi=140)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(parents=True,exist_ok=True)
    flux()
    clocks()
    bounds()
    plot()
