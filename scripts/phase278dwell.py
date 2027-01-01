"""Explicit coherent preparation, hold and projection with a four-step phase scan."""
from phase278base import *
from scipy.sparse import block_diag,diags
from scipy.sparse.linalg import expm_multiply
from phase276base import model
L=3
data=prepare(L)
A=data[0]
_,full=model(L)
records=[];summary=[]
def simulate(i,pin,bare,penalty):
    states=[];mats=[];codes=[];energies=[]
    for j in [1,5]:
        ix,fixed,off,T=restrict(data,i,j)
        M=joint([fixed,off][pin],T,np.pi/4,1)
        pos=(ix[None,:]+len(A.v)*np.arange(2**A.p)[:,None]).ravel()
        if not pin:assert np.linalg.norm((full[pos][:,pos]-M).data)<1e-10
        E,v,_,_=ground(M)
        energies.append(E)
        if bare:
            v=np.zeros(len(pos));v[np.argmin(A.n[ix])]=1
        mats.append(M);codes.append(pos);states.append(v)
    if penalty:
        # Both arms are in one neutral space. Penalise every other charge
        # pattern equally and retain tunnelling via intermediate patterns.
        mask=np.ones(full.shape[0]);mask[np.concatenate(codes)]=0
        M=full+diags(penalty*mask)
        X=np.zeros((len(mask),2))
        for a in range(2):X[codes[a],a]=states[a]
    else:
        M=block_diag(mats,format='csr')
        X=block_diag([v[:,None] for v in states]).toarray()
    np.testing.assert_allclose(X.T@X,np.eye(2),atol=1e-10)
    psi=X.sum(1)/np.sqrt(2)
    result=expm_multiply(-1j*M,psi,start=0,stop=8,num=len(times))
    assert max(abs(np.linalg.norm(result,axis=1)-1))<1e-9
    a,b=(result@X).T
    p,y,vis,peak,slope,offset,res=scan(a,b)
    assert abs(scan(b,a)[4]+slope)<1e-8
    if not penalty and not bare:
        assert abs(slope-(energies[0]-energies[1]))<1e-9 and min(peak)>1-1e-9
        # A constant pulse phase changes the intercept only.
        assert abs(scan(a,b*np.exp(.37j))[4]-slope)<1e-9
        scaled=expm_multiply(-1j*4*M,psi,start=0,stop=2,num=len(times))
        assert np.max(abs(scaled-result))<1e-9
    for t,phi,V,success,prob in zip(times,y,vis,peak,p):
        records.append([i,pin,bare,penalty,t,phi,V,success,*prob])
    first=np.polyfit(times[:21],y[:21],1)[0]
    summary.append([i,pin,bare,penalty,slope,offset,res,min(vis),min(peak),first])
for i in [0,4]:
    for pin in [0,1]:
        for bare in [0,1]:simulate(i,pin,bare,0)
    for penalty in [2,8,32,128]:simulate(i,0,0,penalty)
save('scan','i,pin,bare,penalty,t,phase,visibility,peak,p0,p90,p180,p270',records)
save('dwell','i,pin,bare,penalty,slope,offset,maxError,minVisibility,minPeak,earlySlope',summary)
print(np.round(summary,6))
