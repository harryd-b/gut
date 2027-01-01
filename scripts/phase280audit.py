"""Independent enumeration of the diagonal, reflection and small explicit blocks."""
from phase280solve import *
from phase271base import joint
from scipy.sparse import diags
for a in [-1,0,1]:
    for b in [-1,0,1]:
        for f in [-1,0,1]:
            v=sum(min(1.,2.**(f*f+a*a+b*b-(f+t)**2-(a+t)**2-(b-t)**2))
                  for t in [-1,1] if max(abs(f+t),abs(a+t),abs(b-t))<=1)
            if a==b==0:w=(1+f*f)/4
            elif a==b:w=0
            elif a*b==-1:w=float(a*f>=0)
            else:w=(1+(a-b)*f)/2
            assert v==w
n=0
for i,j in jobs:
    F,H,m,A=build(i,j,0)
    n+=len(F)
    if i%3==0:
        X,M,_,Z=build(i+2,j+2,0)
        flipped=np.column_stack([F[:,:12].reshape(-1,4,3)[:,:,::-1].reshape(-1,12),
                                 -F[:,12:].reshape(-1,5,2)[:,:,::-1].reshape(-1,10)])
        idx={tuple(v):k for k,v in enumerate(X)}
        order=[idx[tuple(v)] for v in flipped]
        assert np.array_equal(Z['V'][order],A['V'])
        assert abs(M[order][:,order]-H).max()<1e-12
print('entries',n)
F,q,D,P=basis(3,3,0,7)
d,V,T=parts(F,q,D,P)
_,M,m,_=build(0,7,1,3)
for w in [.375]:
    A=joint(diags(d+w*V)+sum(T)+sum(T).T,T,np.pi/4,1)
    order=np.arange(M.shape[0]).reshape(m,len(F)).T.ravel()
    assert abs(A[order][:,order]-M-diags(np.repeat(w*V,m))).max()<1e-12
print('local, reflection and explicit block checks passed')
