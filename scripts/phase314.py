"""Self-gravitating clocks, driven dipole shapes and exterior static phase."""
import csv
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp, simpson
from scipy.linalg import solve_banded
from scipy.optimize import brentq
from phase284base import load, fields, cases, charge, qp, read

out = Path(__file__).resolve().parents[1]/'data'/'phase314'
out.mkdir(parents=True,exist_ok=True)
lo,hi = 5e-5,80.
tables = {key:[] for key in ('background','exterior','profiles','moments','spread')}


def background(seed,s,k,m):
    """m is the Proca mass in fixed 4 pi f units."""
    def ode(y,z):
        F,u,V,h,C,a = z
        r = np.exp(y)
        A,N = np.exp(a),1-C
        q = charge(F)
        U = 2*np.sin(F)**2+(s*q**2+(1-s)*(q+h)**2)/r**2
        P = (1-s)*(m*r*V/A)**2/N
        S = np.sin(2*F)+qp(F)*(q+(1-s)*h)/r**2
        return np.array([u,S/N-(1+(C-k*U)/N)*u,-A*(q+h)/r,
                         -m*m*r**3*V/(A*N),k*(N*u*u+U+P)-C,k*(u*u+P/N)])
    def bc(a,b):
        core = (1-s)*(m*lo*a[2]*np.exp(-a[5]))**2/3
        return np.array([a[1]-a[0]+np.pi,b[1]+2*b[0],
                         a[3]+m*m*lo**3*a[2]*np.exp(-a[5])/3,
                         charge(b[0])+b[3]-hi*(1+m*hi)*b[2],
                         a[4]-k*(a[1]**2+core),b[5]])
    y = np.linspace(np.log(lo),np.log(hi),1201)
    sol = solve_bvp(ode,bc,y,seed(y),tol=1e-8,max_nodes=50000)
    assert sol.success,(s,k,m,sol.message)
    return sol


def audit(label,sol,s,k,m):
    y = np.linspace(np.log(lo),np.log(hi),32001)
    r = np.exp(y)
    F,u,V,h,N,A,_ = fields(sol.sol,y)
    q = charge(F)
    U = 2*np.sin(F)**2+(s*q**2+(1-s)*(q+h)**2)/r**2
    P = (1-s)*(m*r*V/A)**2/N
    error = abs((hi*(1-N[-1])-lo*(1-N[0]))-k*simpson(r*(N*u*u+U+P),x=y))
    degree = simpson(qp(F)*u,x=y)
    lapse = A*np.sqrt(N)
    assert min(N)>0 and abs(A[-1]-1)<1e-10 and error<1e-6 and abs(degree-1)<1e-5
    half = np.exp(brentq(lambda z:sol.sol(z)[0]-np.pi/2,y[0],y[-1]))
    row = dict(label=label,s=s,k=k,m=m,center=lapse[0],minN=min(N),half=half,
               degree=degree,constraintError=error,residual=max(sol.rms_residuals))
    if label in cases:
        old = next(a for a in read('branches') if a['branch']==label)
        assert max(abs(row[key]-old[key]) for key in ('half','center','minN'))<1e-5
        assert np.max(abs(sol.sol(y)-load(label)(y)))<1e-5
    tables['background'].append(row)
    for i in range(0,len(y),40):
        tables['profiles'].append(dict(label=label,r=r[i],lapse=lapse[i],speed=A[i]*N[i],
                                       q=q[i],screenedFlux=q[i]+h[i]))


def exterior(label,sol,s):
    for R in (1,2,4,8,16,32,40,64):
        y = np.linspace(np.log(R),np.log(hi),4001)
        F,u,V,h,N,A,_ = fields(sol,y)
        q = charge(F)
        U = 1/hi+simpson(A*q/np.exp(y),x=y)
        electric = s*U+(1-s)*V[0]
        force = A[0]*(q[0]+(1-s)*h[0])
        if R==64:
            assert abs(force-s)<1e-4 and abs(R*electric-s)<1e-4
        for fraction in (1.,.5,.25):
            if R*(1+fraction)>hi:
                continue
            r = np.linspace(R,R*(1+fraction),2001)
            _,_,_,_,Npath,Apath,_ = fields(sol,np.log(r))
            time = simpson(1/(Apath*Npath),x=r)
            tables['exterior'].append(dict(label=label,R=R,fraction=fraction,
                forceCoefficient=force,potentialCoefficient=R*electric,
                massless=R*s*U,massive=R*(1-s)*V[0],delayRatio=time/(R*fraction),
                phase=time*electric/(4*np.pi),phasePerFraction=time*electric/(4*np.pi*fraction),
                farInput=s/(4*np.pi)))


def run():
    roots = {}
    for label,s in cases.items():
        roots[label] = (background(load(label),s,.19,1.),s,.19,1.)
    seed = roots['A'][0].sol
    for k in (.17,.15,.1,.05,0.):
        sol = background(seed,.25,k,1.)
        seed = sol.sol
        roots['g'+str(round(k*100))] = (sol,.25,k,1.)
    for m in (.5,2.):
        seed = roots['g15'][0].sol
        for mass in np.linspace(1.,m,6)[1:]:
            sol = background(seed,.25,.15,mass)
            seed = sol.sol
        roots['m'+str(m)] = (sol,.25,.15,m)
    for label,(sol,s,k,m) in roots.items():
        audit(label,sol,s,k,m)
        exterior(label,sol.sol,s)
        print(label,tables['background'][-1]['center'],flush=True)
    return roots


def dipole(label,sol,s,m,R,n,zeta,taper):
    Y = np.linspace(np.log(.001),np.log(R),n+1)
    dy = Y[1]-Y[0]
    y = Y[1:-1]
    r = np.exp(y)
    F,u,_,_,N,A,_ = fields(sol,y)
    lapse = A*np.sqrt(N)
    mid = (Y[1:]+Y[:-1])/2
    _,_,_,_,Nm,Am,_ = fields(sol,mid)
    p = Am*Nm/np.exp(mid)/dy**2
    M = r/(A*N)
    source = qp(F)*u*np.sqrt(dy/(6*np.pi))
    if taper:
        source /= 1+r*r
    total = np.zeros(4)
    separate = 0.
    for mass,share,channel in [(0,s,'massless'),(m,1-s,'massive')]:
        j = np.sqrt(share)*source
        L = p[:-1]+p[1:]+A*(2/r+mass**2*r)
        edge = -p[1:-1]
        def driven(x,dm2=0.):
            return solve_banded((1,1),np.vstack([np.r_[0,edge],L+x*M+dm2*A*r,np.r_[edge,0]]),j)
        x = zeta**2
        f = driven(x)
        chi = j@f
        W = f*f*r/np.sqrt(N)
        T,S = sum(W/lapse),sum(W*lapse)
        delta = 1e-5 if R<=40 else 2e-6
        derivative = -j@(driven(x+delta)-driven(x-delta))/(2*delta)
        err = abs(derivative/T-1)
        assert err<.001,(label,R,n,channel,err)
        # Formal operator derivative at fixed source, also for the zero-mass channel.
        mass_derivative = -j@(driven(x,delta)-driven(x,-delta))/(2*delta)
        mass_err = abs(mass_derivative/S-1)
        assert mass_err<.001,(label,R,n,channel,mass_err)
        spatial = np.sum(p*np.diff(np.r_[0,f,0])**2)+sum(A*(2/r+mass**2*r)*f*f)
        assert abs((spatial+x*T)/chi-1)<1e-7
        vals = np.array([chi,sum(W),T,S])
        total += vals
        separate += np.sqrt(T*S)
        save_moment(label,R,n,zeta,taper,channel,vals,err,mass_err)
    save_moment(label,R,n,zeta,taper,'combined',total,'')
    joint = np.sqrt(total[2]*total[3])
    assert total[1]<=separate+1e-10 and separate<=joint+1e-10
    tables['spread'].append(dict(label=label,wall=R,n=n,zeta=zeta,taper=taper,
        within=total[1]/separate,between=separate/joint,combined=total[1]/joint))
    if label in cases and R==40 and n==1800:
        ref = next(row for row in read('response') if row['branch']==label and
                   row['geometry']=='own' and row['n']==n and row['R']==R and
                   row['probe']==('taper' if taper else 'rotation'))
        assert abs(total[0]/ref['static' if not zeta else 'half']-1)<.001


def save_moment(label,R,n,zeta,taper,channel,vals,err,mass_err=''):
    chi,W,T,S = vals
    factor = W/np.sqrt(T*S)
    assert 0<factor<=1+1e-9
    tables['moments'].append(dict(label=label,wall=R,n=n,zeta=zeta,taper=taper,
        channel=channel,chi=chi,W=W,T=T,S=S,actualSpatial=chi-zeta**2*T,
        harmonicClock=W/T,arithmeticClock=S/W,factor=factor,derivativeError=err,
        massDerivativeError=mass_err))


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax = plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
    for label,color in [('A','#106969'),('B','#ad451e')]:
        r = [row for row in tables['profiles'] if row['label']==label and .002<row['r']<60]
        ax[0].semilogx([v['r'] for v in r],[v['lapse'] for v in r],label='Root '+label,color=color)
        p = [row for row in tables['exterior'] if row['label']==label and row['fraction']==1]
        for panel,key in [(1,'forceCoefficient'),(2,'phase')]:
            ax[panel].plot([v['R'] for v in p],[v[key] for v in p],color=color,
                           marker='o' if label=='A' else 'x',ms=5,ls='-' if label=='A' else '--')
    ax[0].legend(frameon=False)
    ax[0].set(title='Local clock',ylabel='Rate relative to infinity',xlabel='Radius')
    for panel,limit,title,ylabel in [(1,.25,'Exterior electric force','Scaled force'),
                                      (2,.25/(4*np.pi),'One crossing','Phase magnitude (rad)')]:
        a = ax[panel]
        a.set_xscale('log',base=2)
        a.set_xticks([1,2,4,8,16,32],labels=['1','2','4','8','16','32'])
        a.axhline(limit,color='#334357',linestyle=':',label='Far limit',lw=1.5)
        a.set(title=title,ylabel=ylabel,xlabel='Starting radius')
        a.legend(frameon=False)
    for a in ax:
        a.grid(alpha=.15)
        a.spines[['top','right']].set_visible(False)
    fig.savefig(out/'clocks.png',dpi=155)
    plt.close(fig)


def main():
    roots = run()
    for label,(sol,s,k,m) in roots.items():
        for R,n in [(20,1800),(40,1800),(40,3600),(80,3600)]:
            for zeta,taper in [(0.,False),(0.,True),(.5,False)]:
                dipole(label,sol.sol,s,m,R,n,zeta,taper)
    for name,rows in tables.items():
        with (out/(name+'.csv')).open('w',newline='') as f:
            writer = csv.DictWriter(f,fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)
    plot()
    print('Phase 314 checks passed')


if __name__=='__main__':
    main()
