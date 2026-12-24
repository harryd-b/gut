"""Conditional reconstruction from spherical metric samples. No electron inputs."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import cumulative_simpson
from phase169 import static,base


def derivative(v,y):
    return np.gradient(v,y,edge_order=2)


def invert(r,C,a):
    """Inputs are areal radii, compactness and log lapse factor only."""
    y = np.log(r)
    N = 1-C
    if min(N)<=0:
        raise ValueError("No static chart")
    slope = derivative(a,y)
    if max(abs(slope))<1e-14:
        raise ValueError("No lapse information")
    if min(slope)<-1e-10:
        raise ValueError("Nonmonotone lapse")
    w = np.sqrt(np.maximum(0,slope))
    # Endpoint extensions w ~ r at the centre and w ~ 1/r^2 in the tail.
    arc = w[0]+cumulative_simpson(w,x=y,initial=0)
    root = (arc[-1]+w[-1]/2)/np.pi
    k = root**2
    F = np.pi-arc/root
    V = -w/root
    q = base.charge(F)
    U = (derivative(C,y)+C-N*slope)/k
    # Use the half-winding surface to calibrate length, then hold it fixed.
    j = np.argmin(abs(F-np.pi/2))
    ell2 = r[j]**2*(U[j]-2*np.sin(F[j])**2)/q[j]**2
    if ell2<=0:
        raise ValueError("No positive scale")
    ell = np.sqrt(ell2)
    expected = 2*np.sin(F)**2+ell2*(q/r)**2
    b = slope-derivative(C,y)/N
    eom = derivative(V,y)+(1+b)*V-(np.sin(2*F)+ell2*q*base.qp(F)/r**2)/N
    core = (q>.1)&(q<.95)
    held = core & (abs(F-np.pi/2)>.2)
    lengths = r[held]**2*(U[held]-2*np.sin(F[held])**2)/q[held]**2
    spread = max(abs(lengths/ell2-1))
    return F,q,k,ell,spread,max(abs(eom[core])),j,max(abs(U[held]-expected[held]))


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,curves,pairs = [],[],[]
    for kappa in [.01,.1]:
        sol = static(kappa,fine=True)
        for n in [4001,8001,16001]:
            y = np.linspace(-9,7,n)
            x = np.exp(y)
            truth,velocity,C,a = sol.sol(y)
            for unit in [1.,3.7]:
                r = unit*x
                for control in [False,True]:
                    metric = C.copy()
                    if control:
                        # Positive, smooth perturbation off the calibration point.
                        metric *= 1+.05*np.exp(-((y-.15)/.35)**2)
                    F,q,k,ell,spread,res,j,err = invert(r,metric,a)
                    ef = max(abs(F-truth))
                    eq = max(abs(q-base.charge(truth)))
                    rows.append([kappa,unit,n,int(control),k,ell,ef,eq,spread,res,err])
                    if control:
                        assert spread>.01 and res>.001
                    else:
                        assert max(ef,eq,abs(k/kappa-1),abs(ell/unit-1),spread,res)<.001
                    if unit==1 and n==16001 and not control:
                        for i in range(0,n,40):
                            curves.append([kappa,x[i],C[i],a[i],truth[i],F[i],q[i]])
                        # Conjugation reverses the signed radial profile and flux.
                        # Use the odd extension for the opposite vacuum branch.
                        for sign in [-1,1]:
                            fs,vs = sign*truth,sign*velocity
                            qs = sign*base.charge(sign*fs)
                            cy = kappa*((1-C)*vs**2+2*np.sin(fs)**2+(qs/x)**2)-C
                            ay = kappa*vs**2
                            pairs.append([kappa,sign,qs[-1],max(abs(cy)),max(ay)])
                            if sign==-1:
                                first = (cy,ay)
                            else:
                                np.testing.assert_array_equal(first,(cy,ay))
        print(rows[-2:],flush=True)
    try:
        invert(x,np.zeros_like(x),np.zeros_like(x))
    except ValueError as e:
        assert str(e)=='No lapse information'
    else:
        raise AssertionError('Flat metric should be degenerate')
    base.save(out,'inverse','kappa ruler samples control inferred_kappa length max_F_error max_q_error spread_squared eom residual_U',rows)
    base.save(out,'profiles','kappa radius compactness log_A original recovered unsigned_flux',curves)
    base.save(out,'signs','kappa sign flux max_abs_Cy max_ay',pairs)


if __name__=='__main__':
    run(Path(sys.argv[1]))
