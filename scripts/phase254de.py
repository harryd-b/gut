"""Flux minimization and exact-sector counts for equal area capacity."""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.special import roots_legendre
from phase254abc import pi,save


def graph(L):
    coords=np.indices((L,L,L)).reshape(3,-1).T
    row,col,val,axis,boundary=[],[],[],[],[]
    for i,p in enumerate(coords):
        for k in range(3):
            for step in (-1,1):
                q=p.copy()
                q[k]+=step
                exterior=not (0<=q[k]<L)
                if step<0 and not exterior: continue
                j=len(axis)
                axis.append(k)
                boundary.append(exterior)
                row.append(i);col.append(j);val.append(1.)
                if not exterior:
                    row.append(np.ravel_multi_index(q,(L,L,L)))
                    col.append(j);val.append(-1.)
    return coo_matrix((val,(row,col))).tocsr(),np.array(axis),np.array(boundary)


def solve():
    for L in (5,9,13):
        D,axis,edge=graph(L)
        q=np.zeros(L**3)
        q[len(q)//2]=1
        assert np.array_equal(D.T@np.ones(len(q)),edge)
        for design,weights in [('unit',[1.,1.,1.]),('double',[2.,2.,2.]),('axial',[1.,1.,4.])]:
            C=np.array(weights)[axis]
            p=spsolve(D@diags(C)@D.T,q)
            for label,F in [('free',np.zeros(len(C))),('outer',C*edge/(C@edge)),('local',C*(D.T@p))]:
                defect=np.linalg.norm(D@F-q)
                cost=.5*np.sum(F**2/C)
                total=F@edge
                inside=(D@F)[len(q)//2]
                axial=F[edge&(axis==2)].sum()
                if label=='local':
                    assert defect<1e-11 and abs(total-1)<1e-11
                    np.testing.assert_allclose(cost,q@p/2,atol=1e-12)
                    # Project a test vector onto divergence-free variations.
                    trial=np.cos(np.arange(len(C)))
                    V=trial-D.T@spsolve(D@D.T,D@trial)
                    assert np.linalg.norm(D@V)<1e-10 and abs(V@(F/C))<1e-10
                elif label=='outer':
                    assert abs(total-1)<1e-12 and inside==0
                yield L,design,label,total,inside,defect,cost,axial


def deficit(N,a,x,w):
    # Characteristic function for a cells of each sign among eight states.
    # Integrate Fourier coefficients for sector zero and the difference
    # between sectors zero and one. Use log1p to avoid loss at large N.
    N=np.atleast_1d(N)
    theta=np.minimum(pi,24/np.sqrt(N[:,None]))*(1+x)/2
    loss=2*np.sin(theta/2)**2
    factor=np.exp(N[:,None]*np.log1p(-a/4*loss))
    return -np.log1p(-((factor*loss)@w)/(factor@w))


def counts():
    for order in (64,128):
        x,w=roots_legendre(order)
        for a in (1,2):
            var=a/4
            for N in (8,32,128,512,2048,8192,32768):
                delta=deficit(N,a,x,w)[0]
                if N<=512:
                    counts=[1]
                    for _ in range(N):
                        old=counts
                        counts=[0]*(len(old)+2)
                        for j,m in enumerate(old):
                            counts[j]+=a*m
                            counts[j+1]+=(8-2*a)*m
                            counts[j+2]+=a*m
                    assert sum(counts)==8**N
                    exact=np.log(counts[N]/counts[N+1])
                    assert abs(delta-exact)<1e-12
                else: exact=np.nan
                yield order,a,N,3*N,delta,exact,N*delta,1/(2*var)


def shells():
    for order in (64,128):
        x,w=roots_legendre(order)
        for a in (1,2):
            var=a/4
            for R in (8,16,32,64,128,256,512):
                for step in (1,2,4):
                    r=np.arange(R,16*R,step,dtype=float)
                    N=np.floor(pi*r*r/(3*np.log(2))).astype(int)
                    delta=deficit(N,a,x,w)
                    expected=3*np.log(2)/(2*pi*var*step)*(1-1/16)
                    result=R*delta.sum()
                    if R==512: assert abs(result/expected-1)<.006
                    yield order,a,R,step,N[0],delta[0],result,expected


if __name__=='__main__':
    save('network','L reference constraint total_flux center_divergence residual cost z_exit',solve())
    save('capacity','order a N bits deficit_nats exact_log_ratio scaled limit',counts())
    save('shells','order a R step first_N first_deficit R_times_sum limit',shells())
