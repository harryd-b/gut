"""Phase 161. Neutral sigma field with a degree source for Maxwell."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad, simpson, solve_bvp
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

pi = np.pi


def save(out,name,cols,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(cols.split())
        w.writerows(rows)


def charge(F):
    return ((pi-F)+.5*np.sin(2*F))/pi


def qp(F):
    return -2*np.sin(F)**2/pi


def rhs(y,Y):
    F,V = Y
    return np.array([V,np.sin(2*F)+charge(F)*qp(F)*np.exp(-2*y)-V])


def boundary(l,r):
    return [l[1]-l[0]+pi,r[1]+2*r[0]]


def trial(x):
    F = 2*np.arctan(1/(x*np.sqrt(1+x*x)))
    return np.array([F,-np.sin(F)*(1+x*x/(1+x*x))])


def energies(y,Y):
    x = np.exp(y)
    F,V = Y
    q = charge(F)
    I2 = simpson(x*(V**2+2*np.sin(F)**2),x=y)+2*x[-1]*F[-1]**2+x[0]*V[0]**2
    IC = simpson(q*q/x,x=y)+1/x[-1]
    return I2,IC


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    y = np.linspace(-15,15,30001)
    a,b = energies(y,trial(np.exp(y)))
    size = np.sqrt(b/a)
    print('trial',a,b,size,2*np.sqrt(a*b))
    save(out,'trial','gradient Coulomb scale optimized',[[a,b,size,2*np.sqrt(a*b)]])
    results,stability = [],[]
    for inner,outer,tol in [(1e-4,40,1e-6),(5e-5,80,1e-8)]:
        ends = np.log([inner,outer])
        grid = np.linspace(*ends,501)
        sol = solve_bvp(rhs,boundary,grid,trial(np.exp(grid)/size),tol=tol,max_nodes=50000)
        if not sol.success:
            raise RuntimeError(sol.message)
        y = np.linspace(*ends,20001)
        x = np.exp(y)
        F,V = sol.sol(y)
        q = charge(F)
        dq = qp(F)*V
        I2,IC = energies(y,(F,V))
        half = np.exp(brentq(lambda z:sol.sol(z)[0]-pi/2,*ends))
        rms = np.sqrt(simpson(x*x*dq,x=y)+x[-1]**2*F[-1]**3/pi)
        flux = simpson(dq,x=y)+q[0]
        virial = abs(I2-IC)/I2
        results.append([inner,outer,I2+IC,half,rms,I2,IC,virial,flux,
                        abs(flux-q[-1]),max(sol.rms_residuals),-V[0]/inner])
        print('solution',results[-1])
        if not (min(F)>0 and max(F)<pi and max(V)<0 and abs(flux-1)<1e-5 and virial<.001):
            raise ValueError('radial gate')
        for N in (1000,2000,4000):
            z,h = np.linspace(*ends,N+2,retstep=True)
            f = sol.sol(z[1:-1])[0]
            W = 2*np.cos(2*f)+(qp(f)**2-2*charge(f)*np.sin(2*f)/pi)*np.exp(-2*z[1:-1])
            eigen = eigh_tridiagonal(.25+W+2/h**2,np.full(N-1,-1/h**2),
                         select='i',select_range=(0,2),eigvals_only=True)
            stability.append([outer,N,*eigen])
    save(out,'radial','inner outer I half rms I2 IC virial flux gauss_error bvp_residual slope',results)
    save(out,'stability','outer points low second third',stability)
    print('eigen',stability[-1])
    if max(abs(np.array(results[0][2:5])/results[1][2:5]-1))>.001 or min(row[2] for row in stability)<=0:
        raise ValueError('convergence or stability')
    save(out,'profile','x F V fraction dq_dlogx',zip(x[::20],F[::20],V[::20],q[::20],dq[::20]))
    fluxes = []
    for factor in (.25,.5,1,2,4,8,16,32,64):
        r = half*factor
        f = sol.sol(np.log(r))[0]
        for sign in (-1,1):
            Q = sign*charge(f)
            fluxes.append([sign,factor,r,Q,Q/(4*pi*r*r),I2+IC])
    save(out,'fields','sign half_units radius flux radial_field I',fluxes)
    stretches = []
    for t in (.5,.9,.99,1,1.01,1.1,2):
        g = (2*t+t**-2)/3
        c = quad(lambda v: ((1-v*v)/t+t*t*v*v)**(-.5),0.,1.,epsabs=1e-13)[0]
        stretches.append([t,g,c,g*I2+c*IC,np.sqrt(c*IC/(g*I2)),2*np.sqrt(c*IC*g*I2)])
    save(out,'stretch','t gradient_multiplier Coulomb_multiplier I scale reoptimized',stretches)
    save(out,'dilation','size I2 IC I',[[s,I2*s,IC/s,I2*s+IC/s] for s in (.25,.5,1,2,4)])


if __name__=='__main__':
    run(Path(sys.argv[1]))
