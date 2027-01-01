"""Phase 194: commuting Gaussian detector records without hidden trajectories."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import block_diag, expm
from phase193 import modular, project, lattice, profile, gaussian, R, data, save

I,Z = np.eye(2),np.zeros((2,2))
J = np.block([[Z,I],[-I,Z]])
S = np.array([[0.,1.],[1.,0.]])
delays = (.2,.05,.01,.002,.0004)
widths = (.5,2.,8.,32.)


def states():
    for sign in (-1,1):
        T = np.block([[I,Z],[sign*S,I]])
        yield 'free',sign,T@block_diag(I,.25*I)@T.T,np.block([[Z,I],[Z,Z]])
    for sign in (-1,0,1):
        a,b = .5/np.tanh(1+sign*.5*np.array([1.,-1.]))
        x,z = (a+b)/2,(a-b)/2
        V = np.block([[x*I,-z*R],[z*R,x*I]])
        yield 'rotation',sign,V,modular(V)
    _,w,U,P = lattice(profile(),.005,18,False)
    G,_,_,V,_ = gaussian(w,U.T@P[:,[0,2]])
    yield 'radial',0,V,G
    for sign in (-1,1):
        T = np.block([[I,Z],[sign*S,I]])
        C = T@V@T.T
        yield 'fixed',sign,C,G
        yield 'rebuilt',sign,C,modular(C)


def meter(s,kind):
    # All meters have Var N = s^2 I. Last three use the same kick variance.
    if kind=='plain':
        return block_diag(s*s*I,I/(4*s*s))
    C = {'matched':Z,'local':.25*I,'cross':.25*R}[kind]
    # Minimum uncertainty packets of half the position variance plus
    # classical Gaussian displacements with covariance [[s²/2,C],[Cᵀ,1/(8s²)]].
    base = block_diag(.5*s*s*I,.5*I/s**2)
    noise = np.block([[.5*s*s*I,C],[C.T,.125*I/s**2]])
    assert np.linalg.eigvalsh(noise).min()>-1e-10
    return base+noise


def detector(V,G,t,M,res=0.,one=False):
    # Initial ordering q,p,N,K. Pointer outputs N+Lq, P becomes p-LK.
    L = np.diag([1.,0.]) if one else I
    E = expm(t*G)[:2]
    F,D = E[:,:2],E[:,2:]
    O = np.block([[L,Z,I,Z],[F,D,Z,-D@L]])
    assert np.linalg.norm(O@block_diag(J,J)@O.T)<1e-10
    assert np.linalg.eigvalsh(M+.5j*J).min()>-1e-10
    Vout = O@block_diag(V,M)@O.T+block_diag(Z,res**2*I)
    Y = Vout[2:,2:]
    B = np.linalg.solve(Y,Vout[2:,:2]).T
    W = Vout[:2,:2]-B@Y@B.T
    assert np.linalg.eigvalsh(W).min()>0
    return (I-B)/t,Vout,W


def wave_check(sign,s,t,cov):
    # Free propagation of the post-measurement pure Gaussian at fixed m.
    D = (.5+.5/s**2)*I-1j*sign*S
    F = I+1j*t*D
    T = np.linalg.inv(F)
    errors = []
    for m,y in [(np.zeros(2),np.zeros(2)),(s*np.array([.3,-.7]),np.array([1.,.5])),
                (np.array([.8,.6]),np.array([-.2,1.1]))]:
        b = m/(2*s**2)
        exponent = -.5*y@D@T@y+y@T@b+.5j*t*b@T@b-m@m/(4*s**2)
        logp = 2*exponent.real-np.log(abs(np.linalg.det(F)))-2*np.log(2*np.pi*s)
        z = np.r_[m,y]
        other = -.5*z@np.linalg.solve(cov,z)-.5*np.linalg.slogdet(cov)[1]-2*np.log(2*np.pi)
        errors.append(abs(logp-other))
    assert max(errors)<1e-8
    return max(errors)


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,local,bias,noise = [],[],[],[]
    for name,sign,V,G in states():
        ref,_ = project(V,G)
        if name=='rotation':
            old = np.genfromtxt(data/'phase193/metrics.csv',names=True,delimiter=',')
            prior, = old[(old['beta']==2)&(old['omega']==sign*.5)]
            assert abs(ref[1,0]-prior['symmetric'])<1e-8 and abs(prior['canonical'])<1e-8
        X = V[:2,:2]
        for s in widths:
            M = meter(s,'plain')
            for t in delays:
                B,C,W = detector(V,G,t,M)
                E = expm(t*G)[:2]
                change = np.linalg.norm(C[2:,2:]-E@V@E.T)/np.linalg.norm(E@V@E.T)
                err = np.linalg.norm(B-ref)
                if t==min(delays) and s>=8:
                    assert err<.005, (name,sign,err)
                rows.append([name,sign,s,t,*B.ravel(),*ref.ravel(),err,change])
                if name=='free':
                    one = detector(V,G,t,M,one=True)[1]
                    ix = np.ix_([0,2],[0,2])
                    assert np.max(abs(C[ix]-one[ix]))<1e-8
                    omitted = (1-C[0,2]/C[2,2])/t
                    local.append([sign,s,t,B[0,1],omitted,(1-one[0,2]/one[2,2])/t,
                                  wave_check(sign,s,t,C)])
                if name in ('free','rotation') and sign==1:
                    # Conditional least squares with intercept and two regressors.
                    i,j = (0,1) if name=='free' else (1,0)
                    variance = W[i,i]*np.linalg.inv(C[2:,2:])[j,j]/t**2
                    blurred = detector(V,G,t,M,res=.02)[0]
                    noise.append([name,s,t,1/(4*s*s),variance**.5/1000,
                                  int(np.ceil(variance/(.1*ref[i,j])**2))+4,
                                  B[i,j],blurred[i,j],np.trace(blurred)/2])
            for kind in ('matched','local','cross'):
                meter_cov = meter(s,kind)
                expected = meter_cov[:2,2:]@G[:2,2:].T@np.linalg.inv(X)
                def estimate(dt):
                    return detector(V,G,dt,meter_cov)[0]
                h = .0004
                extrap = (estimate(h)-6*estimate(h/2)+8*estimate(h/4))/3
                residual = np.linalg.norm(extrap-ref-expected)
                assert residual<1e-8, (name,kind,residual)
                bias.append([name,sign,s,kind,*extrap.ravel(),*expected.ravel(),residual])
    save(out,'detector','state sign width delay b11 b12 b21 b22 ref11 ref12 ref21 ref22 error disturbance',rows)
    save(out,'local','sign width delay joint_cross local_only remote_absent log_error',local)
    save(out,'meters','state sign width meter b11 b12 b21 b22 offset11 offset12 offset21 offset22 residual',bias)
    save(out,'precision','state width delay kick_variance se_million shots_10pct slope blurred_slope blurred_diagonal',noise)


if __name__=='__main__':
    run(Path(sys.argv[1]))
