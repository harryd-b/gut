"""Interference and a sine-Gordon breather. All units dimensionless."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import brentq
from phase161 import save

W,ETA = .6,.8
START,STOP = 48.,120.


def cases():
    yield 'free',{}
    for d in (1,-1):
        suffix = 'p' if d==1 else 'm'
        yield 'move_'+suffix,dict(move=d,power=1)
        yield 'offset_'+suffix,dict(power=1,X=.6*d)
        yield 'speed_'+suffix,dict(power=1,v=.008*d)
        yield 'detune_'+suffix,dict(power=1,mean=1.8+.06*d,phase=0.)
    for j in range(4):
        yield 'phase'+str(j),dict(power=1,phase=j*np.pi/2)
    for d in (0,1):
        for beam in (1,-1):
            yield f'single_{d}_{beam}',dict(move=d,power=1,beam=beam)
        yield f'pattern_{d}',dict(move=d,power=1,core=False)
        yield f'half_{d}',dict(move=d,power=.5)
        yield f'fine_{d}',dict(move=d,power=1,h=.05)
    yield 'move_crest',dict(move=1,power=1,phase=0.)
    yield 'move_quarter',dict(move=1,power=1,phase=np.pi/2)
    yield 'phase_clock',dict(power=1,phase=0.,common=np.pi/2)
    yield 'free_speed',dict(v=.008)
    yield 'matched',dict(power=1,move=1,v=fringe(1.8,1))
    yield 'ballistic',dict(v=fringe(1.8,1))


def fringe(mean,move):
    return .12*move/sum(np.sqrt((mean+s*.06*move)**2-1) for s in (1,-1))


def simulate(name,h=.1,power=0.,mean=1.8,move=0,phase=np.pi,common=0.,
             beam=0,X=0.,v=0.,core=True,amplitudes=None,observe=None,snapshot=None):
    dt = .4*h
    x = h*np.arange(-round(180/h),round(180/h)+1)
    def lap(u):
        a = np.zeros_like(u)
        a[2:-2] = (16*(u[1:-3]+u[3:-1])-u[:-4]-u[4:]-30*u[2:-2])/(12*h*h)
        return a
    def acc(u):
        return lap(u)-np.sin(u)
    def energy(u,r):
        return h*(np.sum(r*r/2+2*np.sin(u/2)**2)-np.dot(u,lap(u))/2)
    gam = 1/np.sqrt(1-v*v)
    z = ETA*gam*(x-X)
    theta = -W*gam*v*(x-X)
    B = ETA/W/np.cosh(z)
    y = B*np.sin(theta)
    q = 4*np.arctan(y)*core
    p = 4*gam*B*(W*np.cos(theta)+ETA*v*np.tanh(z)*np.sin(theta))/(1+y*y)*core
    q[:2],q[-2:],p[:2],p[-2:] = 0,0,0,0
    scales = []
    ks = []
    # Each beam has the same energy as a nominal 96-unit plane train.
    target = .5*(.08*power*1.8)**2*96
    for s in (1,-1):
        w = mean+s*.06*move
        k = np.sqrt(w*w-1)
        ks.append(k)
        fixed = None if amplitudes is None else amplitudes[len(scales)]
        if (fixed is None and (not power or (beam and s!=beam))) or fixed==0:
            scales.append(0.)
            continue
        r = -s*x
        a = np.clip((r-14)/16,0,1)
        b = np.clip((130-r)/20,0,1)
        def smooth(t):
            return t**3*(10-15*t+6*t*t)
        def slope(t):
            return 30*t*t*(1-t)**2
        env = smooth(a)*smooth(b)
        deriv = slope(a)*smooth(b)/16-smooth(a)*slope(b)/20
        arg = s*k*x+w*START+common+s*phase/2
        f = env*np.cos(arg)
        g = w*env*np.sin(arg)+(k/w)*deriv*np.cos(arg)
        if fixed is None:
            amp = brentq(lambda A:energy(A*f,A*g)-target,0,.2)
            assert abs(energy(amp*f,amp*g)-target)<1e-10
        else:
            amp = fixed
        q += amp*f
        p += amp*g
        scales.append(amp)
    E = energy(q,p)
    rows = []
    local = abs(x)<=12
    xx = x[local]
    # Fit independent travelling waves only in the no-core controls.
    fit = np.linalg.pinv(np.column_stack((np.exp(1j*ks[0]*xx),np.exp(-1j*ks[1]*xx))))
    for n in range(round(192/dt)+1):
        if snapshot is not None and n in (0,round(192/dt)):
            snapshot(n*dt,x,q,p)
        if n%round(.32/dt)==0:
            t = n*dt
            u,r = q[local],p[local]
            if observe is not None:
                observe(t,xx,u,r)
            rho = .5*(r*r+np.gradient(u,h,edge_order=2)**2)+2*np.sin(u/2)**2
            y = np.tan(u/4)
            osc = r*(1+y*y)/(4*ETA)+1j*W*y/ETA
            weight = abs(osc)**4
            if core:
                loc = xx@weight/weight.sum()
                cen = xx@rho/rho.sum()
                signal = np.interp(loc,xx,osc)
                phi = np.angle(signal)
                strength = abs(signal)
                rel = balance = np.nan
            else:
                loc = cen = np.nan
                right,left = fit@(u+1j*r/mean)
                # The sum at a nominal node has no reliable phase.
                phi = -np.angle(right+left) if phase==0 else np.nan
                strength = abs(right+left) if phase==0 else np.nan
                rel = np.angle(right*left.conjugate())
                balance = (abs(right)-abs(left))/(abs(right)+abs(left)+1e-30)
            rows.append([name,t,cen,loc,phi,strength,energy(q,p)/E-1,h*rho.sum(),rel,balance])
        if n==round(192/dt):
            break
        a = acc(q)
        b = acc(q+.5*dt*p)
        c = acc(q+.5*dt*(p+.5*dt*a))
        d = acc(q+dt*(p+.5*dt*b))
        q,p = q+dt*p+dt*dt*(a+b+c)/6,p+dt*(a+2*b+2*c+d)/6
    drift = max(abs(row[6]) for row in rows)
    print(name,round(rows[-1][3],6),drift,flush=True)
    return [name,h,power,mean,move,phase,common,beam,X,v,int(core),target,*scales,E,drift],rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    setups,history = [],[]
    for name,args in cases():
        meta,rows = simulate(name,**args)
        setups.append(meta)
        history.extend(rows)
    save(out,'runs','name h power mean move phase common beam X v core beam_energy right left energy drift',setups)
    save(out,'trace','name t centroid position angle strength drift local_energy relative_phase imbalance',history)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
