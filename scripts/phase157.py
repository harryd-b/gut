"""Phase 157: geometric transport, vacuum metric symbol and tidal tests."""
from pathlib import Path
import csv
import sys
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.spatial.transform import Rotation

eta = np.diag([-1.,1.,1.,1.])
axes = np.eye(4)
norm = np.linalg.norm


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def save(out, name, columns, rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def transport(out):
    rows = []
    for n in (512,1024):
        k = np.arange(1,n)
        t = np.sqrt(k*(k+1))/2
        X = diags([t,-t],[-1,1],format='csr')
        for s in (0,.1,.5,1,2,4):
            w = expm_multiply(X*s,np.eye(1,n)[0],traceA=0)
            q = np.tanh(s/2)**2
            exact = k[:12]*(1-q)**2*q**(k[:12]-1)
            err = max(abs(w[:12]**2-exact))
            loss = abs(w@w-1)
            rows.append([n,s,w[0]**2,1-w[0]**2,err,loss,q**n*(1+n*(1-q))])
            if n==1024:
                require(err<1e-7 and loss<1e-10,rows[-1])
    save(out,'transport','N distance first leaked max12_error norm_error exact_tail',rows)


def sym(x,y):
    return np.outer(x,y)+np.outer(y,x)


basis = [sym(axes[i],axes[j])/(2 if i==j else np.sqrt(2))
         for i in range(4) for j in range(i,4)]


def symbol(k,h,b,a):
    u = eta@k
    x = k@u
    ric = (x*h+np.outer(k,k)*np.trace(eta@h)-sym(k,h@u))/2
    R = np.trace(eta@ric)
    D = np.outer(k,k)-eta*x
    return b*(ric-eta*R/2)+2*a*D*R


def tidal(k,h):
    return (k[0]**2*h[1:,1:]+np.outer(k[1:],k[1:])*h[0,0]
            -k[0]*sym(k[1:],h[0,1:]))/2


def rank(M):
    s = np.linalg.svd(M,compute_uv=False)
    ranks = [np.count_nonzero(s>eps*max(s[0],1e-13)) for eps in (1e-8,1e-9,1e-10)]
    require(len(set(ranks))==1,s)
    return ranks[1]


def analyze(k,b,a):
    M = np.column_stack([symbol(k,h,b,a).ravel() for h in basis])
    gauge = [sym(k,v) for v in axes]
    G = np.column_stack([h.ravel() for h in gauge])
    require(rank(G)==4,k)
    err = max(norm(symbol(k,h,b,a))/max(1,norm(M)*norm(h)) for h in gauge)
    terr = max(norm(tidal(k,h))/max(1,norm(k)**2*norm(h)) for h in gauge)
    r = rank(M)
    Z = np.linalg.svd(M,full_matrices=False)[2][r:].T
    T = np.column_stack([tidal(k,h).ravel() for h in basis])@Z
    # Compare against full tidal scale so roundoff on pure gauge has zero rank.
    sv = np.linalg.svd(T,compute_uv=False)/max(1,norm(k)**2)
    counts = [np.count_nonzero(sv>eps) for eps in (1e-8,1e-9,1e-10)]
    require(len(set(counts))==1 and max(err,terr)<1e-9,(k,sv))
    return r,6-r,counts[1],err,terr


def metric(out):
    rows, responses = [],[]
    cases = [('Einstein',1,0),('square',0,1),('negative',1,-1/6)]
    cases += [('mixed',1,a) for a in (1/24,1/6,2/3)]
    for name,b,a in cases:
        for tag,d in [('z',np.array([0.,0.,1.])),('oblique',np.array([1.,2.,3.])/np.sqrt(14))]:
            x = np.cross(d,[0.,1.,0.])
            x /= norm(x)
            y = np.cross(d,x)
            plus,cross = np.zeros((4,4)),np.zeros((4,4))
            plus[1:,1:] = np.outer(x,x)-np.outer(y,y)
            cross[1:,1:] = sym(x,y)
            for p in (.25,1.,4.):
                tests = [('null',p),('off',np.hypot(p,np.sqrt(2)))]
                if name=='mixed':
                    tests += [('massive',np.hypot(p,np.sqrt(1/(6*a))))]
                if name=='negative' and p>1:
                    tests += [('tachyon',np.sqrt(p*p-1))]
                for test,w in tests:
                    k = np.r_[-w,p*d]
                    result = analyze(k,b,a)
                    rows.append([name,a,tag,p,test,w,*result])
                    expected = 5 if not b else (2 if test=='null' else int(test!='off'))
                    require(result[1]==expected and result[2]==expected,rows[-1])
            if name!='mixed':
                continue
            mass = 1/np.sqrt(6*a)
            w = 2*mass
            angle = .37
            rot = Rotation.from_rotvec(angle*d).as_matrix()
            for mode,H,p in [('plus',plus,w),('cross',cross,w),('scalar',eta,np.sqrt(w*w-mass*mass))]:
                k = np.r_[-w,p*d]
                E = tidal(k,H)
                res = norm(symbol(k,H,b,a))/max(1,w*w*norm(H))
                gauge = sym(k,np.array([.2,-.4,.7,-.3]))
                shift = norm(tidal(k,H+gauge)-E)/max(1,norm(E))
                A,B,C,D = (x@E@x+y@E@y)/2,(x@E@x-y@E@y)/2,x@E@y,d@E@d
                vec = np.hypot(x@E@d,y@E@d)
                target = E if mode=='scalar' else (np.cos(2*angle)*E+
                    np.sin(2*angle)*tidal(k,cross if mode=='plus' else -plus))
                rot_err = norm(rot@E@rot.T-target)/max(1,norm(E))
                if mode=='scalar':
                    require(abs(D/A-.25)<1e-9 and abs(B)+abs(C)<1e-9,D/A)
                else:
                    require(abs(D)+abs(A)<1e-9 and abs(np.hypot(B,C)-w*w/2)<1e-9,E)
                require(max(res,shift,rot_err,vec)<1e-9,(mode,E))
                responses.append([a,tag,mode,w,p,A,B,C,D,vec,res,shift,rot_err])
    save(out,'symbol','model a direction p test omega rank quotient tidal_rank gauge_eq gauge_tide',rows)
    save(out,'tidal','a direction mode omega p breathing plus cross longitudinal vector residual gauge_shift rotation_error',responses)


def interaction(out):
    rows = []
    for t in (0,np.pi/6,np.pi/4,np.pi/2):
        for phi in (0,np.pi/4):
            p = np.array([np.sin(t)*np.cos(phi),np.sin(t)*np.sin(phi),np.cos(t)])
            q = np.array([-p[0],-p[1],p[2]])
            stress = sym(p,q)
            plus = (stress[0,0]-stress[1,1])/2
            cross = stress[0,1]
            mismatch = (2*np.sqrt(2))**2-norm(p+q)**2
            require(abs(np.hypot(plus,cross)-np.sin(t)**2)<1e-12 and mismatch>=4-1e-12,t)
            rows.append([t,phi,plus,cross,mismatch])
    save(out,'mixing','theta phi plus cross invariant_mass_squared',rows)


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    transport(out)
    metric(out)
    interaction(out)
