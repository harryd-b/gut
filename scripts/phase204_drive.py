"""Evolve the unconstrained j=1 amplitudes after solving Gauss as in Phase 177."""
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import diags, bmat
from phase204 import profile,base,charge,fields,force,L


def operator(sol,R,h):
    x = np.arange(1,round(R/h))*h
    n = len(x)
    F,V = sol.sol(np.log(x))
    s,c = np.sin(F),np.cos(F)
    p,q = base.qp(F),charge(F)
    pp = -4*s*c/np.pi
    b = p*V/(x*x*s)
    # Fourth-order centred differences. u,v are odd at zero, z is even
    # and z(0)=0. Dirichlet at the outer wall.
    def lap(sign):
        diag = np.full(n,30.)
        diag[0] += sign
        diag[-1] -= 1
        return diags([1.,-16.,diag,-16.,1.],[-2,-1,0,1,2],shape=(n,n))/(12*h*h)
    D = diags([1.,-8.,np.r_[1.,np.zeros(n-1)],8.,-1.],
              [-2,-1,0,1,2],shape=(n,n))/(12*h)
    W11 = (2+2*np.cos(2*F))/x**2+(p*p+q*pp)/x**4
    W22 = (2*c*c-V*V)/x**2-2*q*s*c/(np.pi*x**4)
    W12 = -2*L*c/x**2+2*L*q*s/(np.pi*x**4)
    W13 = L*p/x**3
    B = diags(b)@D
    A = bmat([[lap(-1)+diags(W11),diags(W12),diags(W13)],
              [diags(W12),lap(-1)+diags(W22+b*b),B],
              [diags(W13),B.T,lap(1)+diags(2/x**2)]],format='csr')
    assert (A-A.T).nnz==0
    translation,source = fields(sol,x)
    residual = (A@translation.ravel()).reshape(3,-1)
    error = np.max(abs(residual[:,:-2]))
    print('zero-mode residual',error,flush=True)
    assert error<.02*(h/.025)**3.8
    drive = force(x,source)
    return A,translation.ravel(),source.ravel(),drive.ravel()


def evolve(op,R,h,duration,sign,rest,eff):
    A,T,S,D = op
    step = .4*h
    end = 24.
    assert R>8+end
    # Normalization of time integral is 1 in the linear response calculation.
    def pulse(t):
        return sign*2*np.sin(np.pi*t/duration)**2/duration if 0<t<duration else 0.
    pred = sign*eff/rest
    old = np.zeros_like(T)
    u = old.copy()
    work = impulse = 0.
    last_energy = 0.
    factor = h/3
    series = []
    maxerr = peak = 0.
    for i in range(round(end/step)):
        t = i*step
        g = pulse(t)
        Ku = A@u
        following = 2*u-old-step**2*Ku
        if g:
            following += (step**2*g)*D
            work += .5*factor*g*(D@(following-old))
        impulse += step*g
        if i%round(.02/step)==0 or i==round(end/step)-1:
            v = (following-old)/(2*step)
            velocity = factor*(S@v)
            momentum = factor*(T@v)
            peak = max(peak,abs(velocity))
            maxerr = max(maxerr,abs(momentum-eff*(impulse-.5*step*g)))
            series.append([t,factor*(S@u),velocity,momentum,eff*(impulse-.5*step*g)])
            if t>duration:
                half = (following-u)/step
                last_energy = .5*factor*(half@half+following@Ku)
        old,u = u,following
    t,pos,vel,mom,expected = np.array(series).T
    late = t>=18
    slope = np.polyfit(t[late],pos[late],1)[0]
    err = abs(slope/pred-1)
    balance = abs(last_energy/work-1)
    summary = [R,h,duration,sign,pred,slope,err,eff*sign/slope,peak,
               maxerr,work,balance,1-eff**2/(2*rest*work)]
    print(*[round(float(a),9) for a in summary],flush=True)
    return summary,np.array(series)


def run(out):
    info = np.genfromtxt(out/'mass.csv',names=True,delimiter=',')[-1]
    sol = profile()
    rows,curves = [],[]
    for R,h in [(40,.025),(40,.0125),(40,.00625),(48,.00625)]:
        op = operator(sol,R,h)
        for duration,sign in [(1,1),(6,1)]+([(1,-1)] if R==48 else []):
            row,series = evolve(op,R,h,duration,sign,info['rest'],info['tapered'])
            rows.append(row)
            if R==48:
                curves.extend([duration,sign,*s] for s in series)
    base.save(out,'drift','R h duration sign predicted slope drift_error inferred_mass peak momentum_error work balance excess_fraction',rows)
    base.save(out,'motion','duration sign time position velocity momentum impulse',curves)
    # Retain the under-resolved pilot mesh in the output.
    assert all(r[6]<.01 and r[9]<.01 and r[11]<1e-6 for r in rows[2:])
    np.testing.assert_allclose(rows[-1][5],-rows[-3][5],atol=1e-10)
    for i in (0,1):
        np.testing.assert_allclose([rows[i+2][5],rows[i+4][5]],rows[i+6][5],rtol=.01)
        assert rows[i][6]>rows[i+2][6]>rows[i+4][6]


if __name__=='__main__':
    run(Path(sys.argv[1]))
