"""Zero and nonzero Fourier responses to the prescribed Phase 216 history."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import j0
from phase161 import save
from phase207 import rule,eye,core,jac
from phase207_tail import mul
from phase216 import L
from phase218 import pairs


def currents(n):
    # Integrate on the moving ball, the support of the time derivative.
    # Azimuth around x integrates the transverse cosine to a Bessel J0.
    r,w = rule(n)
    mu,v = rule(n)
    r,mu = .75*r,2*mu-1
    xx = np.outer(r,mu)
    rr = np.outer(r,np.sqrt(1-mu**2))
    xyz = np.stack([xx,rr,0*xx],axis=-1)
    vol = 4*np.pi*.75*np.outer(w*r*r,v)
    h = .01/n
    U = core(xyz,eye)
    dU = jac(xyz,eye,h)
    weights = vol[...,None]*j0(rr[...,None]*2*np.pi*np.arange(4)/L)
    u,wt = rule(3*n)
    d = L*(u-np.sin(2*np.pi*u)/(2*np.pi))
    coeff = wt*(1-np.cos(2*np.pi*u))
    records = []
    for distance in d:
        p = xyz.copy()
        p[...,0] = (xx+distance+L/2)%L-L/2
        B = core(p,-eye)
        dB = jac(p,-eye,h)
        # At fixed lab position minus the displacement derivative
        # differentiates only the moving factor along x.
        columns = [mul(U,B),mul(dU[...,0],B)]
        for i in (1,2):
            columns.append(mul(dU[...,i],B)+mul(U,dB[...,i]))
        J = -np.linalg.det(np.stack(columns,axis=-1))/(2*np.pi**2)
        records.append(np.sum(weights*J[...,None],axis=(0,1)))
    return u,coeff[:,None]*np.array(records)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,calibration = [],[]
    previous = None
    for n in (24,48,80,112):
        u,F = currents(n)
        k = np.arange(4)
        results = []
        for duration in (10.,12.,16.):
            phase = 2*np.pi*duration*np.outer(u,k)/L
            A = abs(np.sum(F*np.exp(1j*phase),axis=0))
            results.extend(A)
            rows.append([n,duration,*A])
            if n==112:
                for site,q in pairs():
                    for j in (1,2,3):
                        signal2 = 2/L*A[j]**2
                        noise = j/(4*L*q*q)
                        ratio = j*signal2/(8*noise*A[j]**2)
                        calibration.append([duration,site,j,A[j],signal2,noise,ratio])
                        assert abs(ratio-q*q)<1.e-12
        if previous is not None:
            change = max(abs(np.array(results)-previous))
            print(n,change,rows[-3:],flush=True)
        previous = np.array(results)
    save(out,'pump','nodes duration winding mode1 mode2 mode3',rows)
    save(out,'response','duration u k form_factor signal_squared variance conditional_ratio',calibration)
    assert abs(A[0]-1)<.0001 and change<.0001


if __name__=='__main__':
    run(Path(sys.argv[1]))
