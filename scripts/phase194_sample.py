"""Synthetic detector records for the pre-specified reversal check."""
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import expm
from phase194 import I, R, detector, meter, save

N,T,S = 1_000_000,.05,.5


def fit(gram,cols,j):
    # Columns 0 and 1 are final positions, 2 is response, 3 is intercept.
    A = np.linalg.inv(gram[np.ix_(cols,cols)])
    b = gram[cols,2]
    coef = A@b
    variance = (gram[2,2]-coef@b)/(N-len(cols))
    return coef[j],np.sqrt(A[j,j]*variance)


def sample(out):
    rng = np.random.default_rng(194)
    rows,contrasts = [],[]
    for name in ('rotation','free'):
        i,j = (1,0) if name=='rotation' else (0,1)
        for kind in ('plain','matched','cross'):
            pair = []
            for sign in (-1,1):
                if name=='rotation':
                    omega = sign*.5
                    a,b = .5/np.tanh(1+omega*np.array([1.,-1.]))
                    x,z = (a+b)/2,(a-b)/2
                    V = np.block([[x*I,-z*R],[z*R,x*I]])
                    G = 2*np.block([[omega*R,I],[-I,omega*R]])
                    target = 2*(.5-np.sinh(1)/np.sinh(2))
                else:
                    L = np.fliplr(I)*sign
                    V = np.block([[I,L],[L,1.25*I]])
                    Z = np.zeros((2,2))
                    G = np.block([[Z,I],[Z,Z]])
                    target = 1.
                M = meter(S,kind)
                exact,cov,_ = detector(V,G,T,M)
                # Gaussian Wigner integration, valid here for the commuting records.
                root = np.linalg.cholesky(V)
                evolve = expm(T*G)[:2]
                gram = np.zeros((4,4))
                for _ in range(N//10000):
                    q,p = np.split(root@rng.standard_normal((4,10000)),2)
                    n,k,u,v = np.split(rng.standard_normal((8,10000)),4)
                    if kind=='plain':
                        n,k = S*n,k/(2*S)
                    else:
                        noise = -R@u if kind=='cross' else v
                        n,k = S*(n+u)/np.sqrt(2),(k+.5*noise)/(S*np.sqrt(2))
                    m = q+n
                    y = evolve@np.vstack((q,p-k))
                    A = np.vstack((y,(y[i]-m[i])/T,np.ones(10000)))
                    gram += A@A.T
                coef,se = fit(gram,[0,1,3],j)
                assert abs(coef-exact[i,j])<5*se
                local = local_se = np.nan
                if name=='free':
                    local,local_se = fit(gram,[0,3],0)
                    assert abs(local-(1-cov[0,2]/cov[2,2])/T)<5*local_se
                pair.append((coef,se,exact[i,j]))
                rows.append([name,kind,sign,coef,se,exact[i,j],local,local_se])
            minus,plus = np.array(pair)
            odd,_,theory = (plus-minus)/2
            error = np.hypot(plus[1],minus[1])/2
            assert abs(odd-theory)<5*error
            contrasts.append([name,kind,odd,error,theory,target,(plus[0]+minus[0])/2])
    save(out,'sample','state meter sign slope se exact local local_se',rows)
    save(out,'contrast','state meter odd se finite limit even',contrasts)


if __name__=='__main__':
    sample(Path(sys.argv[1]))
