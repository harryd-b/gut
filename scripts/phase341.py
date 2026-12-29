"""Selection tests for the Phase 332 product. No fitted physical constants."""
from itertools import combinations_with_replacement
from fractions import Fraction as F
import numpy as np
from sympy import Matrix
from phase332 import patterns, A
from phase161 import save
from pathlib import Path

out = Path(__file__).resolve().parents[1]/'data'/'phase341'
out.mkdir(exist_ok=True)
S = patterns().astype(int)
A = A.astype(int)
I = np.eye(12,dtype=int)
J = np.ones_like(A)
assert np.all(A.sum(0)==6) and np.array_equal(A@S[:,1:],-2*S[:,1:])


def automorphisms():
    # Extend a partial injection only when every known adjacency agrees.
    def extend(p,remaining):
        i = len(p)
        if i==12:
            yield np.array(p)
            return
        for j in sorted(remaining):
            if all(A[i,k]==A[j,l] for k,l in enumerate(p)):
                yield from extend(p+[j],remaining-{j})
    for p in extend([],set(range(12))):
        assert np.array_equal(A[p][:,p],A)
        R = np.where(abs(S.T@S[p])==12,np.sign(S.T@S[p]),0)
        if np.array_equal(R.T@R,np.eye(11,dtype=int)):
            assert np.array_equal(S@R,S[p])
            yield p,R
        else:
            yield p,None


def classify():
    all_ops = list(automorphisms())
    ops = [(p,R) for p,R in all_ops if R is not None]
    save(out,'operations','sites signed_columns',[
        [' '.join(map(str,p)),' '.join(map(str,((1+abs(R).argmax(0))*R.sum(0))))]
        for p,R in ops])
    # Sum of the representation is group order times the fixed-space projector.
    total = sum(R for p,R in ops)
    print('graph',len(all_ops),'catalogue',len(ops),'fixed rank',Matrix(total).rank(),
          'diagonal',np.diag(total),'global reversal',any(np.array_equal(R[1:,1:],-np.eye(10)) for p,R in ops))
    unseen = set(combinations_with_replacement(range(12),2))
    basis,rows = [],[]
    while unseen:
        a,b = min(unseen)
        orbit = {tuple(sorted((p[a],p[b]))) for p,R in ops}
        unseen -= orbit
        x = np.zeros_like(A)
        for i,j in orbit:
            x[i,j] = x[j,i] = 1
        basis.append(x)
        rows.append([a,b,len(orbit),int(a==b),A[a,b],x.sum(0).min(),x.sum(0).max()])
    save(out,'orbits','i j size diagonal edge row_min row_max',rows)
    print('orbits',rows)
    return ops,basis


def integer_test(ops):
    h = np.eye(11,dtype=int)[[1,2,7,9]].T@[1,-1,-1,1]
    e = np.eye(11,dtype=int)[0]
    assert len(ops)==48
    assert np.array_equal(sum(R for p,R in ops),48*np.outer(e,e)+12*np.outer(h,h))
    assert not (S@h).any()
    assert all(np.array_equal(R@h,h) for p,R in ops)
    # Exact lattice basis from a rational nullspace with identity free columns.
    B = np.array([list(x) for x in Matrix(S).nullspace()],int)
    assert np.array_equal(B[:,7:],np.eye(4)) and not (S@B.T).any()
    assert np.gcd.reduce(abs(B@h))==2
    assert not ((S[[0,1,3,11]].sum(0)-2*h)%4).any()
    rows = []
    for name,n in zip(['common','primary','h','k1','k2','k3','k4'],[e,np.eye(11,dtype=int)[1],h,*B]):
        b = S@n
        rows.append([name,*n,n@h,b[[0,1,3,11]].sum()//2%2,*b])
    save(out,'winding','case '+' '.join('n'+str(j) for j in range(11))+' hidden parity '+
         ' '.join('B'+str(j) for j in range(12)),rows)


def metric_test(basis):
    # Directions in the symmetric commutant invisible on selected subspaces.
    def dim(mats,observe):
        cols = np.array([observe(b).ravel() for b in mats]).T
        return len(mats)-Matrix(cols).rank()
    edge = [b for b in basis if not (b*(J-I-A)).any()]
    assert len(edge)==3 and len(basis)==5
    rows = []
    for label,mats in [('full',basis),('edge',edge),('equal_edges',[I,A])]:
        for test,fn in [('balanced',lambda b:b@S[:,1:]),
                        ('balanced_fixed_diagonal',lambda b:np.r_[(b@S[:,1:]).ravel(),b.diagonal()]),
                        ('all_neutral',lambda b:b@(12*I-J))]:
            rows.append([label,len(mats),test,dim(mats,fn)])
    assert [r[-1] for r in rows]==[3,2,1,1,0,0,1,0,0]
    save(out,'dimensions','family parameters held free',rows)
    rows = []
    for label,matrix,denom in [('unit',I,1),('edge',10*I+A,8),('full',12*I+J,12),
                               ('edge_soft',14*I-A,16)]:
        assert np.array_equal(matrix@S[:,1:],denom*S[:,1:])
        assert np.array_equal(matrix,matrix.T)
        values = Matrix(matrix.tolist()).eigenvals()
        assert all(v>0 for v in values)
        common = F(int(matrix[0].sum()),denom)
        assert np.all(matrix.sum(1)==int(matrix[0].sum()))
        rows.append([label,str(common),str(1/common),str(F(int(matrix[0,0]),denom)),
                     str(F(int(min(values)),denom)),np.array_equal(matrix@(12*I-J),denom*(12*I-J))])
    save(out,'metrics','case common_norm relative_residue diagonal smallest all_neutral_unchanged',rows)


def local_density(S,points,directions,order):
    # Signed quaternion basis elements. Directions are right increments.
    # Derivative columns are left-trivialised, so no numerical determinants.
    def mul(a,b):
        x,y = abs(a),abs(b)
        sign = int(np.sign(a*b))
        if x==1 or y==1:
            return sign*max(x,y)
        if x==y:
            return -sign
        return sign*(9-x-y)*(1 if (x,y) in ((2,3),(3,4),(4,2)) else -1)
    def inv(x):
        return x if abs(x)==1 else -x
    rows = []
    for signs in S:
        u = 1
        d = np.zeros(3,int)
        for j in order:
            value = points[j] if signs[j]==1 else inv(points[j])
            for axis,index in enumerate(directions):
                dx = mul(points[j],axis+2)
                if signs[j]==-1:
                    dx = inv(dx)
                d[axis] = mul(d[axis],value) if index!=j else mul(u,dx)
            u = mul(u,value)
        cols = np.array([mul(inv(u),v) for v in d])
        assert min(abs(cols))>=2
        rows.append(int(Matrix((np.eye(3,dtype=int)[abs(cols)-2]*np.sign(cols)[:,None]).tolist()).det()))
    return np.array(rows)


def ordering(ops):
    # At a point X1=i, others 1, use right increments i,j,k on 1,0,2.
    pts = [1]*11
    pts[1] = 2
    orders = [abs(R).argmax(0).tolist() for p,R in ops]
    rows = []
    for order in orders:
        forward = local_density(S,pts,[1,0,2],order)
        reverse = local_density(S,pts,[1,0,2],order[::-1])
        assert np.array_equal(forward,reverse)
        rows.append([' '.join(map(str,order)),int(forward.sum()),int(reverse.sum())])
    assert {row[1] for row in rows}=={-4,4}
    save(out,'ordering','order sum_forward sum_reverse',rows)
    # Independent parity check for the axial turn. Reversing the product
    # exchanges its prefix and suffix. Use a fixed test angle and arbitrary turns.
    f = S[:,1:]*np.linspace(-.14,.2,10)
    def dipole(f):
        left = np.cumsum(f,axis=1)-f
        return np.sin(f)*np.sin(2*left+f-f.sum(1,keepdims=True))
    z = dipole(f)
    np.testing.assert_allclose(z,-dipole(f[:,::-1])[:,::-1],atol=1e-14)
    assert np.max(abs(z))>1e-3


def induction():
    from scipy.integrate import simpson
    from phase282core import solve
    from phase161 import charge,qp
    rows = []
    c = np.sign(S.T@S[:,1])
    assert np.array_equal(S@c,4*S[:,1])
    for outer,n,tol in [(40,2001,1e-6),(80,4001,5e-8)]:
        sol = solve(0.,.004/outer,outer,tol)
        assert sol.success
        r = np.linspace(.2,.6,n)
        F0,u,V,h = sol.sol(np.log(r))
        x = (r-.4)/.2
        bump = (1-x*x)**3
        deriv = -6*x*(1-x*x)**2/.2
        flux = charge(F0)+h
        for a in (0.,.5,1.):
            def change(b):
                H = bump*b
                Q = (1-a)*(charge(F0)+3*(charge(H)-1))+a*charge(F0+3*H)
                energy = 9*((b*r*deriv)**2+2*np.sin(H)**2)+((Q+h)**2-flux**2)/r**2
                return simpson(energy,x=r)/(8*np.pi)
            predicted = simpson(6*a*flux*qp(F0)*bump/r**2,x=r)/(8*np.pi)
            step = 1.e-6
            fd = (change(step)-change(-step))/(2*step)
            assert abs(fd-predicted)<1e-9
            assert change(.001)>0 if a==0 else change(.001)<0
            rows.append([outer,a,predicted,fd,change(.001)])
    np.testing.assert_allclose(np.array(rows)[:3,2:],np.array(rows)[3:,2:],atol=1e-7)
    save(out,'induction','outer product_weight slope finite_difference change_at_0.001',rows)


if __name__=='__main__':
    ops,basis = classify()
    integer_test(ops)
    metric_test(basis)
    ordering(ops)
    induction()
