"""Breathing and axial twist. Time and distance in Phase 161 units."""
from pathlib import Path
import sys
import numpy as np
from phase197 import grid, model, root


def coefficients(right, cells, signed=False, widths=(1.,)):
    x,F,V,W,h = grid(right,cells)
    ref = np.loadtxt(root/'phase195/profile.csv',delimiter=',',skiprows=1)[-1]
    I2,_,_,_,_,H,_ = ref
    src = np.genfromtxt(root/'phase196/currents.csv',names=True,dtype=None,
                        encoding='utf8',delimiter=',')
    case = 'cancel' if signed else 'original'
    rec = src[(src['outer']==80)&(src['case']==case)][0]
    dq = model.qp(F)*V*h*(1+rec['lambda']*np.cos(F))
    s = np.sqrt(rec['IC']/I2)
    U = 1/(1+(x[:,None]/np.array(widths))**2)
    R = -2*U*(1-U)  # x times radial derivative
    Y = np.column_stack((np.ones(len(x)),U))
    K = Y.T@(W[:,None]*Y)
    # Apply the l=1 Green kernel in linear time.
    d = dq[:,None]*Y
    r = x[:,None]
    inside = np.cumsum(r**2*d,axis=0)/r
    outside = r*r*(np.cumsum((d/r)[::-1],axis=0)[::-1]-d/r)
    L = d.T@(inside+outside)/3
    L = (L+L.T)/2
    assert abs(3*L[0,0]/rec['D']-1)<1e-4
    m = Y.T@(x*x*dq)
    assert abs(m[0]-rec['r2'])<1e-7
    P = R.T@((h*x*np.sin(F)**2)[:,None]*R)
    b = W@R
    B = 1.5*H*s
    C = 1.5*rec['IC']/s**3
    return s,K,L,m,b,P,B,C


def local(data):
    s,K,L,m,b,P,B,C = data
    A = s**3*K+s*L
    I = A[0,0]
    k = A[0,1:]/I
    kp = 2*s*s*(K[0,1:]-k*K[0,0])/I
    ell = s*s*b/I
    D = A[1:,1:]-I*np.outer(k,k)
    f = kp+ell
    curvature = s*s*m[0]*f-2*s*(m[1:]-m[0]*k)
    return I,D,f,curvature


def loop(data, size, angle, phase, spin, n=4096):
    s0,K,L,m,b,P,B,C = data
    t = np.arange(n)*2*np.pi/n
    s = s0+size*np.cos(t)
    ds = -size*np.sin(t)
    a = angle*np.cos(t-phase)
    da = -angle*np.sin(t-phase)
    I = s**3*K[0,0]+s*L[0,0]
    mix = (s**3*K[0,1]+s*L[0,1])*da-s*s*b[0]*a*ds
    common = (spin-mix)/I
    residual = np.max(abs(I*common+mix-spin))
    extra = s*s*(m[0]*(common-spin/I)+m[1]*da)
    actual = 2*np.pi*extra.mean()
    expected = -np.pi*size*angle*np.sin(phase)*local(data)[3][0]
    assert residual<1e-12
    np.testing.assert_allclose(actual,expected,rtol=.001,atol=1e-13)
    return actual,expected,residual


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows = []
    for signed in (False,True):
        for right,n in [(40,6000),(80,12000),(80,24000)]:
            data = coefficients(right,n,signed)
            for label,size,phase in [('forward',.01,np.pi/2),('reverse',.01,-np.pi/2),
                                     ('in_phase',.01,0.),('fixed',0.,np.pi/2),
                                     ('small',.001,np.pi/2)]:
                result = loop(data,size,.02,phase,.01)
                zero = loop(data,size,.02,phase,0.)
                assert abs(result[0]-zero[0])<1e-13
                rows.append([int(signed),right,n,label,size,.02,phase,*result])
        np.testing.assert_allclose([r[7] for r in rows[-15:-5:5]],rows[-5][7],rtol=.001)
        print(rows[-5])
    model.save(out,'cycles','signed outer cells case size angle phase integral leading J_error',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
