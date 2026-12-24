"""Does the Gaussian modular velocity act as a local multiplier?"""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal, solve_triangular
from phase171 import profile, potential, base


def responses(X,Y):
    L = np.linalg.cholesky(X)
    sq,U = np.linalg.eigh(L.T@Y@L)
    nu = np.sqrt(sq[-3:][::-1])
    U = U[:,-3:][:,::-1]
    assert min(nu-.5)>1e-10,nu
    eps = np.log1p(1/(nu-.5))
    p = solve_triangular(L.T,U,lower=False)
    velocity = (L@U)*(eps/nu)
    np.testing.assert_allclose(p.T@velocity,np.diag(eps/nu),atol=1e-9)
    return p,velocity,nu-.5


def fit(x,p,v,m,mask):
    norm = np.linalg.norm(v[mask,:m],axis=0)
    a,b = p[:,:m]/norm,v[:,:m]/norm
    rate = (a*b).sum(1)/(a*a).sum(1)
    err = np.linalg.norm((rate[:,None]*a-b)[mask])/np.sqrt(m)
    return rate,err


def run(out):
    sol = profile()
    out.mkdir(exist_ok=True,parents=True)
    rows,points = [],[]
    for h in [.02,.01,.005]:
        for wall in [12,18]:
            x = np.arange(1,round(wall/h))*h
            fitted = {}
            for free in [True,False]:
                d = potential(sol,x,free)+2/h**2
                lam,U = eigh_tridiagonal(d,np.full(len(x)-1,-1/h**2))
                assert min(lam)>0
                w = np.sqrt(lam)
                A = U[:round(2/h)]
                XX,YY = (A/(2*w))@A.T,(A*(w/2))@A.T
                for R in [.5,1.,2.]:
                    n = round(R/h)
                    r = x[:n]
                    mask = (r>=R*.1)&(r<=R*.8)
                    p,v,occ = responses(XX[:n,:n],YY[:n,:n])
                    for m in [2,3]:
                        f,e = fit(r,p,v,m,mask)
                        fitted[free,R,m] = f
                        rows.append([h,wall,int(free),R,R+h/2,m,*occ,e])
                        if wall==18:
                            print(h,int(free),R,m,e,occ[-1],flush=True)
                        if not free:
                            ref = fitted[True,R,m]
                            for probe in [.1,.2,.3,.4]:
                                i = round(probe/h)-1
                                points.append([h,wall,R,m,probe,ref[i],f[i],f[i]/ref[i],
                                               (f[i]/ref[i])/(f[round(.2/h)-1]/ref[round(.2/h)-1])])
    base.save(out,'locality','step wall free radius midpoint modes occupation1 occupation2 occupation3 residual',rows)
    base.save(out,'rates','step wall radius modes probe free charged ratio relative_to_point2',points)


if __name__=='__main__':
    run(Path(sys.argv[1]))
