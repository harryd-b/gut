"""Neutral initial constraints, clock transport and vacuum modes. R=c=1."""
from pathlib import Path
import numpy as np
from numpy import pi
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import polar
from phase161 import save
from phase307 import gamma
from phase208_modes import run as modes
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1]/'data'/'phase315'
I = np.eye(4)


def shape(x):
    z = np.minimum(x, .99999)
    t = np.tanh(z/(1-z*z))
    return pi*(1-t), -pi*z*(1-t*t)*(1+z*z)/(1-z*z)**2


def constraints(k, step, sample=None):
    lo = 1e-5
    def rhs(y, v):
        C, a, g, p = v
        x = np.exp(y)
        F, u = shape(x)
        A, N = np.exp(a), 1-C
        return (k*(N*u*u+2*np.sin(F)**2)-C, k*u*u, A*p/x**3,
                4*k*x**3*np.sin(F)**2*g/(A*N))
    sol = solve_ivp(rhs, (np.log(lo), 0), [k*(pi*lo)**2, 0, 1, 4*k*pi*pi*lo**5/5],
                    method='DOP853', max_step=step, rtol=1e-10, atol=1e-17,
                    t_eval=np.linspace(np.log(lo), 0, 4001))
    assert sol.success
    x = np.exp(sol.t)
    C, a, g, p = sol.y
    A, N = np.exp(a-a[-1]), 1-C
    p *= np.exp(a[-1])
    norm = g[-1]+p[-1]/3
    g, p = g/norm, p/norm
    F, u = shape(x)
    mass_err = abs(C[-1]-simpson(k*(N*u*u+2*np.sin(F)**2), x=x))
    spin_err = abs(p[-1]-simpson(4*k*x*x*np.sin(F)**2*g/(A*N), x=x))
    assert N.min()>0 and max(mass_err, spin_err)<1e-8
    if sample is not None:
        return np.interp(sample,x,g), np.interp(sample,x,A*np.sqrt(N))
    return [k,step,N.min(),A[0]*np.sqrt(N[0]),C[-1],1-g[0],p[-1]/3,mass_err,spin_err]


def geometry():
    rows, probes = [], []
    for k in (.01,.03,.05):
        pair = [constraints(k,h) for h in (.06,.02)]
        rows.extend(pair)
        assert np.allclose(pair[0][2:7], pair[1][2:7], rtol=1e-8, atol=1e-11)
        C, B = pair[-1][4], pair[-1][6]
        for x in (2,4,8,16,32,64):
            N = 1-C/x
            for spin in (-.01,0,.01):
                w = spin*B/x**3
                h = 2*pi*x*x*w/N
                phi = np.linspace(0,2*pi,257)
                # Rephase t by a periodic smooth function on the ring.
                assert abs(np.sum(h/256-np.diff(.1*np.sin(3*phi)))-h)<1e-13
                probes.append([k,x,spin,w,h,-2*h,-4*h,np.sqrt(N),-C/(2*x*x)])
    save(out,'constraints','k step minN lapse0 C1 drag0 B mass_error spin_error',rows)
    save(out,'rings','k x Omega omega integral phase1 phase2 lapse minus_lapse_squared_derivative_half',probes)
    print(rows[3])
    return np.array(probes)


def transport(x, m, sign=1, tilt=0., add=0., reverse=False, based=False):
    phi = np.arange(m)*2*pi/m
    F = np.full(m,shape(x)[0])
    if based:
        arm = np.linspace(0,F[0],m//4,endpoint=False)
        F = np.r_[arm,F,F[0],arm[:0:-1]]
        phi = np.r_[np.zeros(len(arm)),phi,np.zeros(len(arm))]
    s = sign*np.sin(F)
    U = np.array([np.cos(F),s*np.cos(phi),s*np.sin(phi)*np.cos(tilt),
                  s*np.sin(phi)*np.sin(tilt)]).T
    X = np.einsum('na,aij->nij',U,gamma)
    if reverse:
        X = X[np.r_[0,len(X)-1:0:-1]]
    return product(X,add), X


def product(X,add=0.):
    Y = np.roll(X,-1,axis=0)
    T = (I+Y@X)/2
    R = T/np.sqrt(np.trace(T.conj().transpose(0,2,1)@T,axis1=1,axis2=2).real/4)[:,None,None]
    assert np.allclose(polar(T[0])[0],R[0],atol=1e-12,rtol=0)
    d = add/len(X)
    R = (np.cos(d)*I+1j*np.sin(d)*Y)@R
    assert np.max(abs(R@X-Y@R))<1e-12
    W = I
    for r in R:
        W = r@W
    assert np.linalg.norm(W.conj().T@W-I)<1e-10
    return W


def mixed():
    # Tangent rectangle at the initial slice, using normal observers.
    rows = []
    for dx in (.02,.005,.001):
        x = .4+np.array([-1,1,1,-1])*dx/2
        g, lapse = constraints(.03,.02,x)
        F = shape(x)[0]
        for dt in (.02,.005):
            for spin in (-.01,0,.01):
                for sign in (-1,1):
                    phi = -spin*g/lapse*np.array([0,0,dt,dt])
                    X = (np.cos(F)[:,None,None]*gamma[0]+
                         (sign*np.sin(F))[:,None,None]*(np.cos(phi)[:,None,None]*gamma[1]+
                                                        np.sin(phi)[:,None,None]*gamma[2]))
                    W = product(X)
                    E = np.linalg.eigh(X[0])[1]
                    blocks = [v.conj().T@W@v for v in np.hsplit(E,2)]
                    det = max(abs(np.angle(np.linalg.det(h))) for h in blocks)
                    rate = np.linalg.norm(W-I)/(dx*dt)
                    if sign==-1:
                        mirror = gamma[0]@W@gamma[0]
                    if spin<0:
                        opposite = rate
                    assert det < 1e-12
                    if sign==1:
                        assert np.linalg.norm(W-mirror)<1e-12
                    assert abs(rate-(opposite if spin else 0))<1e-8
                    rows.append([dx,dt,spin,sign,rate,det])
    save(out,'mixed','dx dtau Omega degree norm_per_area max_det_angle',rows)


def clocks():
    rows, pairs = [], []
    rng = np.random.default_rng(315)
    for x in (.25,.4,.6,.8,1.2):
        for m in (32,128,512,2048):
            W,X = transport(x,m)
            assert np.linalg.norm(transport(x,m,reverse=True)[0]-W.conj().T)<1e-10
            assert np.linalg.norm(transport(x,m,-1)[0]-gamma[0]@W@gamma[0])<1e-10
            V = np.linalg.eigh(X)[1]
            for label, E in [('-',V[:,:,:2]),('+',V[:,:,2:])]:
                H = E[0].conj().T@W@E[0]
                angles = np.sort(np.angle(np.linalg.eigvals(H)))
                # Independent local U(2) frame changes and overlap polar factors.
                E = E@np.linalg.qr(rng.normal(size=E.shape[:1]+(2,2))+
                                   1j*rng.normal(size=(m,2,2)))[0]
                L = np.roll(E,-1,axis=0).conj().transpose(0,2,1)@E
                a,_,b = np.linalg.svd(L)
                Z = np.eye(2)
                for r in a@b:
                    Z = r@Z
                err = np.linalg.norm(Z-E[0].conj().T@W@E[0])
                det = np.angle(np.linalg.det(H))
                assert max(err,abs(det))<1e-10
                rows.append([x,m,label,*angles,det,err])
    for a in (-1,1):
        for b in (-1,1):
            W = transport(.4,512,b,1.1,based=True)[0]@transport(.25,512,a,based=True)[0]
            if a==b==-1:
                base = W
            err = np.linalg.norm(W-base)
            assert err<1e-10
            pairs.append([a,b,err,np.linalg.norm(W-I)])
    save(out,'loops','x edges block low high det_angle frame_error',rows)
    save(out,'pairs','degree1 degree2 difference distance_from_identity',pairs)
    controls = []
    for add in (-.2,0,.2):
        W,X = transport(.4,512,add=add)
        E = np.linalg.eigh(X[0])[1]
        phases = [np.angle(np.linalg.det(v.conj().T@W@v)) for v in np.hsplit(E,2)]
        assert np.allclose(phases,[-2*add,2*add],atol=1e-11)
        controls.append([add,*phases])
    save(out,'ambiguity','inserted minus_det plus_det',controls)
    print(rows[15],max(abs(r[5]) for r in rows),max(r[6] for r in rows),pairs)
    return rows


def plot(probes,rows):
    fig,(a,b)=plt.subplots(1,2,figsize=(9,3.8),layout='constrained')
    d = probes[(probes[:,0]==.03)&(probes[:,2]==.01)]
    for j,label in [(3,'Frame rate'),(4,'Ring integral'),(8,'Rest attraction')]:
        a.loglog(d[:,1],d[:,j]/d[0,j],'o-',label=label)
    a.set(xlabel='Radius / R',ylabel='Relative to radius 2R',title='Exterior geometry')
    a.legend()
    q = np.array([[r[0],*r[3:6]] for r in rows if r[1]==2048 and r[2]=='+'])
    for j,label in [(1,'Lower'),(2,'Upper'),(3,'Determinant')]:
        b.plot(q[:,0],q[:,j],'o--' if j==3 else 'o-',label=label)
    b.set(xlabel='Radius / R',ylabel='Phase (rad)',title='Modular transport (+ block)')
    b.legend()
    fig.savefig(out/'connection.png',dpi=180)
    plt.close(fig)


if __name__ == '__main__':
    out.mkdir(exist_ok=True,parents=True)
    modes(out)
    mixed()
    plot(geometry(),clocks())
