"""Cyclic crossing as a response. Exact carrier tests and finite pulse controls."""
from itertools import product,combinations
from pathlib import Path
import csv
import numpy as np
from sympy import Matrix,eye
from phase161 import save

out=Path(__file__).resolve().parents[1]/'data'/'phase350'
out.mkdir(exist_ok=True)
with np.load(out.parent/'phase125'/'Amax.npz') as data:
    X=data['readings'][data['blocks']==0].astype(int)
    J=data['omega'].astype(int)
X=X[np.argsort(X%2@[8,4,2,1])]
O=X@J@X.T
A=O**2
T=O[:,:,None]*O[None,:,:]*O.T[:,None,:]
D=np.array([np.outer(x,x@J) for x in X])
U=D.sum(0)
omega=np.sqrt(18.)
I=np.eye(4,dtype=int)


def uniqueness():
    # Unknown function of the three pair readings including zeros.
    vals=list(product([-1,0,1],repeat=3))
    E=np.eye(27,dtype=int)
    def row(x):return E[vals.index(x)]
    eq=[]
    for a,b,c in vals:
        v=row((a,b,c))
        eq.extend([v-row((-a,b,-c)),v-row((-a,-b,c)),v-row((a,-b,-c)),
                   v+row((-a,-b,-c))])
    N=Matrix(np.array(eq).tolist()).nullspace()
    assert len(N)==1 and N[0]==Matrix([a*b*c for a,b,c in vals])
    with (out.parent/'phase310'/'actions.csv').open() as f:
        group=[np.array(list(map(int,r['matrix'].split()))).reshape(4,4)
               for r in csv.DictReader(f) if r['surface']=='A']
    # Invariant bilinears on the real carrier, computed by group averaging.
    mats=np.eye(16,dtype=int).reshape(16,4,4)
    B=sum(g.T@mats@g for g in group)
    rank=lambda a:Matrix(a.reshape(-1,16).tolist()).rank()
    assert rank(B)==2 and rank(B+B.transpose(0,2,1))==1
    assert all(np.array_equal(g.T@J@g,J) and np.array_equal(g@U,U@g) for g in group)
    assert np.array_equal(U@U,-18*I) and np.array_equal(O@O@O,-18*O)
    # Derive the generator in the weak subspace from the commutator.
    P=Matrix(A.tolist())
    W=P*(P-6*eye(12))*(P+2*eye(12))/(-32)
    assert W.rank()==3 and W*W==W
    B=np.array(8*W,int)
    assert np.array_equal(B@B,8*B)
    M=(B@D.reshape(12,16)).reshape(-1,4,4)
    for i,j in product(range(12),repeat=2):
        c=np.einsum('a,b,abc->c',B[i],B[j],T)
        lhs=M[i]@M[j]-M[j]@M[i]
        assert np.array_equal(8*lhs,-np.einsum('a,aij->ij',c,M))
        assert np.array_equal(U@M[i],M[i]@U)
    assert Matrix(M.reshape(-1,16).tolist()).rank()==3
    assert not (B@T.sum(2)).any()


def shear():
    rows=[]
    for k in range(12):
        def measured(t):
            R=I+t*D[k]
            assert np.array_equal(R.T@J@R,J)
            return (X@J@R@X.T)**2
        for t in (1,2,-3):
            assert np.array_equal(measured(t)-measured(-t),4*t*T[:,:,k])
        for i,j in combinations(range(12),2):
            rows.append([i,j,k,O[i,j],measured(1)[i,j],measured(-1)[i,j],T[i,j,k]])
    save(out,'shears','i j k initial_signed plus_squared minus_squared cyclic',rows)
    # Free response from solving exp(t U) on the carrier.
    S=T.sum(2)
    assert np.array_equal(O*(O@O),S)
    rows=[]
    for k in range(12):
        deriv=X@J@D[k]@X.T
        assert np.array_equal(O*deriv,T[:,:,k])
    for h in (.04,.02,.01,.005):
        def pair(t):
            flow=np.cos(omega*t)*I+np.sin(omega*t)*U/omega
            return (X@J@flow@X.T)**2
        d=(pair(h)-pair(-h))/(4*h)
        np.testing.assert_allclose(d,np.sinc(2*omega*h/np.pi)*S,atol=1e-12)
        rows.append([h,abs(d-S).max(),np.linalg.norm(d)])
    save(out,'free','step max_error norm',rows)
    print('triangles',np.count_nonzero(T)//6,'free',np.unique(S,return_counts=True))


def pulses():
    # Even probe (1-cos(a Q))/a^2. Vacuum expectation of a Weyl word.
    cov=-(O@O)/(2*omega)
    goal=-T
    rows=[]
    for a in (.4,.2,.1,.05,.025):
        h=.7
        result=np.zeros_like(T,dtype=float)
        for r,s in product([-1,1],repeat=2):
            comm=-np.sin(.5*a*a*r*s*O)/(2*a**4)
            weight=np.exp(-.5*a*a*(cov.diagonal()[:,None]+cov.diagonal()[None,:]+2*r*s*cov))
            angle=a*h*(r*O[:,None,:]+s*O[None,:,:])
            result+=(comm*weight)[:,:,None]*(-2*np.sin(angle/2)**2)/h**2
        rows.append([a,h,abs(result-goal).max(),abs(result[T==0]).max(),np.mean(result[T!=0]/goal[T!=0])])
    save(out,'pulses','a displacement max_error zero_leak triangle_ratio',rows)
    print('bounded',rows[-1])
    assert rows[-1][2]<.002 and all(y[2]<x[2] for x,y in zip(rows,rows[1:]))


def modular():
    # K=f(total occupation) on two canonical oscillators. Each shell has n+1 states.
    rows=[]
    for alpha,beta in [(1.,0.),(.45,.08),(.2,.3)]:
        for cutoff in (32,64):
            n=np.arange(cutoff,dtype=float)
            f=alpha*n+beta*n*n
            p=np.exp(-f)
            p/=sum((n+1)*p)
            wt=(n[:-1]+1)*(n[:-1]+2)/2*(p[:-1]-p[1:])
            delta=np.diff(f)
            rate=wt@delta
            assert abs(sum(wt)-1)<1e-10
            def response(t):
                return (wt@np.cos(delta*t))*O+(wt@np.sin(delta*t))*(O@O)/omega
            step=1e-5
            deriv=(response(step)**2-response(-step)**2)/(4*step)
            err=abs(deriv*omega/rate-T.sum(2)).max()
            assert err<1e-8
            rows.append([alpha,beta,cutoff,rate/omega,err,wt@np.cos(delta*.7),wt@np.sin(delta*.7)])
    save(out,'modular','alpha beta cutoff factor normalised_error cosine sine',rows)
    print('modular',rows[1::2])


def descent():
    # Test the entire real space of symmetric 4 by 4 response forms.
    Y=Matrix(T.reshape(-1,12).tolist())
    assert Y.rank()==10 and (Y.T*Y).eigenvals()=={0:2,12:3,20:6,36:1}
    assert Y*Matrix(A.tolist()).nullspace()[0]==Matrix.zeros(144,1)
    assert Y*Matrix(A.tolist()).nullspace()[1]==Matrix.zeros(144,1)
    Z=X.T@X
    assert np.array_equal(O@O,-X@J@Z@J.T@X.T)
    assert np.array_equal(Z@J@Z@J,-18*I)
    # Use an arbitrary anisotropic positive response for a round trip.
    B=np.diag([1,2,3,4])
    R=-X@J@B@J.T@X.T
    c=Matrix(np.array([np.outer(x,x).ravel() for x in X]).T.tolist())
    assert c.rank()==10
    w,free=c.gauss_jordan_solve(Matrix(B.ravel().tolist()))
    w=w.subs({x:0 for x in free})
    assert Y*w==Matrix((O*R).ravel().tolist())
    # A separate canonical pair per edge. Each site sums its endpoints.
    edges=[(i,j) for i,j in combinations(range(12),2) if O[i,j]]
    F=np.zeros((12,2*len(edges)),int)
    for l,(i,j) in enumerate(edges):
        F[i,2*l]=1
        F[j,2*l+1]=O[i,j]
    Jbig=np.kron(np.eye(len(edges),dtype=int),[[0,1],[-1,0]])
    assert np.array_equal(F@Jbig@F.T,O)
    assert np.array_equal(F@F.T,6*np.eye(12,dtype=int))
    # Interpolate with a commuting spectator per site. This control retains
    # the initial slope even when operator descent is broken.
    rows=[]
    null=np.r_[-1,1,1,np.zeros(9,dtype=int)]
    assert not (X.T@null).any()
    diagnostics=[]
    for name,slope,rank in [('carrier',O@O,4),('edges',-F@F.T,12),
                            ('carrier_plus_spectators',O@O-np.eye(12,dtype=int),12)]:
        assert Matrix(slope.tolist()).rank()==rank
        diagnostics.append([name,rank,-null@slope@null,-slope[0,0],O[0,1]*slope[0,1]])
        for i,j in combinations(range(12),2):
            rows.append([name,rank,i,j,O[i,j],slope[i,j],O[i,j]*slope[i,j]])
    assert [r[2] for r in diagnostics]==[0,18,3]
    save(out,'null','model rank null_cost single_cost pair_half_slope',diagnostics)
    save(out,'descent','model rank i j crossing derivative half_squared_slope',rows)
    save(out,'tomography','sector dimension squared_singular_value',
          [[l,d,e] for l,d,e in [(0,1,36),(4,3,12),(6,2,0),(8,6,20)]])
    for l,e in [(0,36),(4,12),(6,0),(8,20)]:
        for x in Matrix((6*np.eye(12,dtype=int)-A-l*np.eye(12,dtype=int)).tolist()).nullspace():
            assert (Y.T*Y)*x==e*x


if __name__=='__main__':
    uniqueness()
    shear()
    pulses()
    modular()
    descent()
