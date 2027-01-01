"""Real link Hessian, density stiffness and independent neutral-potential check."""
from phase274base import strip,save,lowest,solve
from phase271base import Space,parts,joint
from scipy.sparse import diags
import numpy as np

for L in [3,5]:
    links,P=strip(L)
    I=np.eye(2*L)
    D=np.array([I[i]-I[j] for i,j in links])
    A=Space(links,P)
    assert np.array_equal(A.F@D,A.Q)
    H=joint(*parts(A),np.pi/4,1)
    start=np.random.default_rng(274).normal(size=H.shape[0])*1e-5
    start[:len(A.v)]+=A.v
    E,v=lowest(H,start)
    print('vacuum',L,len(v),E,flush=True)
    if L==5:assert abs(E-.3254644360112982)<1e-9
    def contract(w):
        return A.F.T@(w*v).reshape(-1,len(A.v)).sum(0)
    assert np.linalg.norm(contract(v))<1e-8
    def source(f):
        b=(v.reshape(-1,len(A.v))*f).ravel()
        return b-v*(v@b)
    chi=np.zeros((len(links),len(links)))
    errs=[]
    for j in range(len(links)):
        x,err=solve(H,E,source(A.F[:,j]),v)
        chi[:,j]=2*contract(x)
        errs.append([L,j,err])
        print('link',j,err,flush=True)
    assert np.linalg.norm(chi-chi.T)<1e-8
    chi=(chi+chi.T)/2
    C=D.T@chi@D
    assert np.linalg.norm(C.sum(1))<1e-10
    assert np.linalg.eigvalsh(C)[1]>1e-7
    K=np.linalg.pinv(C,hermitian=True,rcond=1e-10)
    np.testing.assert_allclose(C@K,I-1/(2*L),atol=1e-8)
    f=I[0]-I[-1]
    x,err=solve(H,E,source(A.Q@f),v)
    np.testing.assert_allclose(2*D.T@contract(x),C@f,atol=1e-8)
    if L==3:
        fd=[]
        for h in [.04,.02,.01,.005]:
            vals=[lowest(H-diags(s*h*np.tile(A.Q@f,2**len(P))),v)[0] for s in [-1,1]]
            estimate=(2*E-sum(vals))/h**2
            fd.append([h,*vals,f@C@f,estimate,abs(estimate-f@C@f)])
        assert fd[-1][-1]<fd[0][-1]/40
        save('curvature','h,Eminus,Eplus,linear,estimate,error',fd)
        continue
    save('solves','L,link,residual',errs)
    for name,M in [('flux',chi),('density',C),('stiffness',K)]:
        save(name,','.join('c'+str(i) for i in range(len(M))),M)
