"""Stationary axial dipole constraint with reciprocal sigma and vector response."""
from phase294pair import write,np
from phase293wave import mode
from phase291seed import fields,background,k,target,rad
from scipy.sparse import diags,bmat,hstack
from scipy.sparse.linalg import splu
from functools import lru_cache

@lru_cache(None)
def wave(l):
    r,b,q,V,j,d,Z,w,u,ref=mode(l,.00625,10)
    # J per equilibrium optical distance for a circulating axial Maxwell mode.
    return r[:d],abs(u[:d])**2/b[:d],w.real/l

def solve(p,g,n,R,profile=None):
    s=p/100
    r=np.geomspace(.0001,R,n+1)
    dr=np.diff(r);x=(r[:-1]+r[1:])/2
    F,u,V,h,N,A,hy=fields(background(p,g) if profile is None else profile,np.log(x))
    q=rad.charge(F);dq=-2*np.sin(F)**2*u/(np.pi*x)
    b=A*N
    D=diags([-1/dr,1/dr],[0,1],shape=(n,n+1))
    M=diags([.5*np.ones(n),.5*np.ones(n)],[0,1],shape=(n,n+1))
    def form(L,w,H):return L.T@diags(w*dr)@H
    def ends(lo,hi):return diags(np.r_[lo,np.zeros(n-1),hi])
    outer=3*R**3/(4*g)
    G=form(D,x**4/(4*g*A),D)+ends(0,outer)
    S=form(M,x*x*np.sin(F)**2/b,M)
    K=[];C=[]
    for mass,c,P in [(0,np.sqrt(s),q),(1,np.sqrt(1-s),q+h)]:
        K.append(form(D,b,D)+form(M,A*(2/x**2+mass),M)+ends(2*b[0]/r[0],1 if mass else 1/R))
        C.append(c*(form(M,dq,M)+form(D,P,M)))
    H=bmat([[G+S,-C[0],-C[1]],[-C[0].T,-K[0],None],[-C[1].T,None,-K[1]]],format='csc')
    inv=splu(H)
    one=np.ones(n+1);zero=np.zeros(n+1)
    source=np.concatenate([B.T@one for B in (S,-C[0],-C[1])])
    def response(rhs):return np.split(inv.solve(rhs),3)
    w,a,v=response(source)
    def J(w,a,v,omega):
        return np.array([one@(S@(omega-w)),one@(C[0]@a),one@(C[1]@v)])/(6*np.pi)
    parts=J(w,a,v,1)
    I=sum(parts)
    asym=outer*w[-1]/(6*np.pi)
    locked=(one@(S@one)+sum(one@(B@splu(L.tocsc()).solve(B.T@one)) for B,L in zip(C,K)))/(6*np.pi)
    assert abs(asym/I-1)<1e-6 and 0<I<locked
    meta=dict(s=s,kappa=g,n=n,R=R)
    row=dict(**meta,inertia=I,core=parts[0],massless=parts[1],massive=parts[2],
             infinity=asym,noDrag=locked,central=w[0],ring=np.interp(.483122,r,w),
             dipole=R*a[-1],balance=asym/I-1)
    if profile is None and p==target and g==k:
        for j in range(0,n+1,max(1,n//400)):
            profiles.append(dict(**meta,r=r[j],drag=w[j],maxwell=a[j],proca=v[j]))
        for l in [16,32,48,64]:
            rr,weight,pattern=wave(l)
            j=M.T@(dr*np.interp(x,rr,weight,left=0,right=0))
            j/=sum(j)
            W,U,T=response(np.r_[6*np.pi*j,zero,zero])
            induced=sum(J(W,U,T,0))
            splitting=j@w
            error=outer*W[-1]/(6*np.pi)-induced-1
            assert max(abs(error),abs(induced+splitting))<1e-6
            coupling.append(dict(**meta,ell=l,pattern=pattern,dragFraction=splitting,
                inducedCoreJ=induced,asymptoticJ=outer*W[-1]/(6*np.pi),
                fixedCoreOmegaShift=-induced/I,reciprocity=induced+splitting,
                balance=error,centralShift=W[0]))
    return row

if __name__=='__main__':
    profiles=[];coupling=[]
    rows=[solve(target,k,n,R) for n,R in [(2000,80),(4000,80),(8000,80),(4000,40),(4000,60)]]
    for p,g in [(23.6,k),(23.7023,k),(24,k),(25,k),(26,k),(target,.1898),(target,.1902)]:
        rows.append(solve(p,g,4000,80))
    write('rotation',rows);write('profiles',profiles);write('response',coupling)
    print(rows[2],coupling[11])
