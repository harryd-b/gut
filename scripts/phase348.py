"""Exact finite graph tests. No input Lie bracket in the representation audit."""
from itertools import combinations, product
from pathlib import Path
import numpy as np
from sympy import Matrix, eye
from phase235_core import A,V
from phase341 import automorphisms
from phase161 import save

out=Path(__file__).resolve().parents[1]/'data'/'phase348'
out.mkdir(exist_ok=True)
labels=[int(''.join(map(str,row)),2) for row in V]
removed=set(range(16))-set(labels)
def pairing(x,y):
    return (((x&5)<<1 | (x&10)>>1)&y).bit_count()%2


def planes():
    rows=[]
    for a,b,c in combinations(range(1,16),3):
        if a^b!=c:
            continue
        L=[x for x in range(1,16) if x not in (a,b,c)]
        B=Matrix([[pairing(x,y) for x in L] for y in L])
        degrees=list(B*Matrix.ones(12,1))
        spec=(Matrix.diag(*degrees)-B).charpoly().as_expr().factor()
        rows.append([a,b,c,int({0,a,b,c}==removed),pairing(a,b),min(degrees),max(degrees),str(spec)])
    assert len(rows)==35 and sum(r[3] for r in rows)==1
    assert sum(r[4]==0 for r in rows)==15 and all(r[4]==0 for r in rows if r[3])
    save(out,'planes','a b c archived pairing min_degree max_degree characteristic',rows)
    print(set(tuple(r[4:]) for r in rows))


def representations():
    ps=[p for p,R in automorphisms()]
    assert len(ps)==48
    group={tuple(p) for p in ps}
    assert all(tuple(p[q]) in group for p in ps for q in ps)
    # Test whether any graph permutation fails to preserve the binary parent.
    for p in ps:
        image={x:labels[p[i]] for i,x in enumerate(labels)}
        image[0]=0
        for i,j in combinations(labels,2):
            image.setdefault(i^j,image[i]^image[j])
        assert len(set(image.values()))==16
        assert all(image[i^j]==image[i]^image[j] and pairing(i,j)==pairing(image[i],image[j])
                   for i,j in product(range(16),repeat=2))
    L=6*eye(12)-Matrix(A.tolist())
    spaces=(0,4,6,8)
    projectors=[]
    for i in spaces:
        B=eye(12)
        for j in spaces:
            if i!=j:
                B=B*(L-j*eye(12))/(i-j)
        assert B*B==B and L*B==i*B
        projectors.append(B)
    assert sum(projectors,Matrix.zeros(12))==eye(12)
    def char(p):
        x=[sum(B[i,int(p[i])] for i in range(12)) for B in projectors]
        assert all(a.is_Integer for a in x)
        return np.array(list(map(int,x)))
    table={tuple(p):char(p) for p in ps}
    rows=[]
    for p in ps:
        a,b,c=[table[tuple(q)] for q in (p,p[p],p[p[p]])]
        e2=(a*a-b)//2
        e3=(a**3-3*a*b+2*c)//6
        rows.append([*a,e3[1],e2[2],a[1]*e2[1],a[2]*e2[3],e3[3],e2[2]*a[3],a[2]*a[3]*a[3],a[3]*e2[3],a[1]*a[2],a[2]*a[3]])
    T=np.array(rows)
    save(out,'characters','permutation c0 c4 c6 c8 det4 det6 weak H_RR RRR HH_R H_R_end R_RR W_H H_R',
         [[' '.join(map(str,p)),*r] for p,r in zip(ps,rows)])
    ans=[]
    for name,mask in [('all',T[:,0]==1),('weak_oriented',T[:,4]==1),('pair_oriented',T[:,5]==1),('both_oriented',(T[:,4]==1)&(T[:,5]==1))]:
        X=T[mask]
        nums=np.r_[(X[:,:4]**2).sum(0),X[:,4:].sum(0)]
        assert not (nums%len(X)).any()
        ans.append([name,len(X),*(nums//len(X))])
        print(ans[-1])
    save(out,'invariants','group order end0 end4 end6 end8 vol4 vol6 weak H_RR RRR HH_R H_R_end R_RR W_H H_R',ans)
    assert [r[8:11] for r in ans]==[[0,0,0],[1,1,0],[0,0,2],[1,2,4]]
    assert all(r[-1]==0 for r in ans)
    return ps,projectors,[p for p,t in zip(ps,T) if t[4]==t[5]==1]


def orientation(ps,proj,oriented):
    # All traces and the signed cycle construction use exact arithmetic.
    P=[eye(12)[list(map(int,p)),:] for p in ps]
    Z=[z for z in P if z!=eye(12) and all(z*q==q*z for q in P)]
    assert len(Z)==1
    Z=Z[0]
    W,H,R=proj[1:]
    parts=[W,H,R*(eye(12)+Z)/2,R*(eye(12)-Z)/2]
    chars=Matrix([[(q*T).trace() for T in parts] for q in P])
    assert chars.T*chars==48*eye(4)
    O=[eye(12)[list(map(int,p)),:] for p in oriented]
    inv=[p for p in O if p!=eye(12) and p*p==eye(12)]
    assert len(inv)==3 and all(p*q==q*p for p in inv for q in inv)
    cycle=next(q for q in O if q!=eye(12) and q**3==eye(12))
    assert len({tuple((p*cycle**i)) for p in [eye(12)]+inv for i in range(3)})==12
    D=Matrix([[0,0,1],[1,0,0],[0,1,0]])
    frames=[]
    for T in [parts[0],parts[2],parts[3]]:
        axis=(eye(12)+inv[0])*T
        assert axis.rank()==1
        x=axis.columnspace()[0]
        B=Matrix.hstack(x,cycle*x,cycle**2*x)
        assert B.T*B==(x.T*x)[0]*eye(3) and cycle*B==B*D
        assert inv[0]*B==B*Matrix.diag(1,-1,-1)
        frames.append(B)
    # Map traceless real diagonals into H by a cyclic frame.
    h=H.columnspace()[0]
    B=Matrix.hstack(h,cycle*h,cycle**2*h)
    assert B.rank()==2 and B*Matrix.ones(3,1)==Matrix.zeros(12,1)
    assert all(p*B==B for p in inv)
    frames.insert(1,B)
    rows=[]
    for j,M in enumerate(frames):
        for i in range(3):
            rows.append([['weak','diagonal','skew','imaginary'][j],i,*M[:,i]])
    save(out,'frames','sector axis '+' '.join('site'+str(i) for i in range(12)),rows)
    save(out,'generators','role permutation',[[role,' '.join(str(list(q.row(i)).index(1)) for i in range(12))]
        for role,q in [('central',Z),('half_turn',inv[0]),('cycle',cycle)]])
    # Structure constants from the EXTRA matrix product. Verify all real
    # commutators and Jacobi in the chosen coordinates.
    from sympy import I,zeros
    units=eye(3)
    su=[I*Matrix.diag(1,-1,0),I*Matrix.diag(0,1,-1)]
    for sign in (-1,1):
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3
            Y=units[:,j]*units[:,k].T
            su.append((Y+sign*Y.T)*(I if sign==1 else 1))
    assert all(X.conjugate().T==-X and X.trace()==0 for X in su)
    M=Matrix.hstack(*(X.reshape(9,1) for X in su))
    assert M.rank()==8
    for U in [D,Matrix.diag(1,-1,-1)]:
        for i in range(3):
            for start in [2,5]:
                assert U*su[start+i]*U.T==sum((U[j,i]*su[start+j] for j in range(3)),zeros(3))
    def comm(x,y): return x*y-y*x
    rows=[]
    for i,j in combinations(range(8),2):
        c=M.gauss_jordan_solve(comm(su[i],su[j]).reshape(9,1))[0]
        assert all(t.is_real for t in c)
        rows.append([i,j,*c])
    save(out,'control','i j '+' '.join('c'+str(i) for i in range(8)),rows)
    assert comm(*su[:2])==zeros(3)
    for x,y,z in combinations(su,3):
        assert comm(x,comm(y,z))+comm(y,comm(z,x))+comm(z,comm(x,y))==zeros(3)
    print('control Jacobi',56)


def pauli():
    # Hermitian Pauli words local order I,Z,X,Y. Bracket [P,Q]/(2i).
    from sympy import I,kronecker_product
    local=[eye(2),Matrix.diag(1,-1),Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]])]
    M=[kronecker_product(local[i//4],local[i%4]) for i in range(16)]
    rows=[]
    table={}
    for i,j in product(range(16),repeat=2):
        k=i^j
        z=(M[i]*M[j]-M[j]*M[i])/(2*I)
        coeff=int((z*M[k]).trace()/4)
        assert z==coeff*M[k] and abs(coeff)==pairing(i,j)
        table[i,j]=coeff if k in labels else 0
        if i<j and i in labels and j in labels and coeff:
            rows.append([i,j,k,coeff,int(k in labels)])
    save(out,'pauli','i j result sign retained',rows)
    assert set(labels)|{r[2] for r in rows}==set(range(1,16))
    fails=[]
    for i,j,k in combinations(labels,3):
        value=sum(table[a,b]*table[a^b,c] for a,b,c in [(i,j,k),(j,k,i),(k,i,j)])
        if value:
            fails.append([i,j,k,i^j^k,value])
    assert fails
    save(out,'jacobi','i j k result coefficient',fails)
    print('Pauli',len(rows),sum(r[-1] for r in rows),len(fails),fails[0])


if __name__=='__main__':
    planes()
    ps,projectors,oriented=representations()
    orientation(ps,projectors,oriented)
    pauli()
