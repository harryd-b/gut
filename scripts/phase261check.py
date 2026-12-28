"""Compare the actual sampled single y-link and occupation to exact open cubes."""
from pathlib import Path
import numpy as np
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'/'phase261'
raw=np.loadtxt(root/'cube.csv',delimiter=',',skiprows=1)
checks=[]
for d in [0,1]:
    F,edges=basis(2,0,d)
    n=(F**2).sum(1)
    H,p=parent(n,edges,2)
    M=H.toarray()+np.diag(.025*n/2)
    E,U=np.linalg.eigh(M)
    O=F[:,0]
    def prop(t):
        return (U*np.exp(-t*E))@U.T
    for b in [0,.025/8]:
        guide=p*np.exp(-b*n)
        r=1.04*12
        W=np.eye(len(p))
        i,j=edges
        for a,c in [(i,j),(j,i)]:
            rate=np.minimum(1.,2.**(n[a]-n[c]))
            W[a,c]+=rate*np.exp(-b*(n[c]-n[a]))/r
            np.add.at(W,(a,a),-rate/r)
        W-=np.diag(.025*n/(2*r))
        np.testing.assert_allclose(r*(W-np.eye(len(p))),-M*guide[None,:]/guide[:,None],atol=2e-14)
        for t in (64,128,256):
            v=prop(t/2)@p
            a=O*(prop(t/2-2)@p)
            norm=v@v
            exact=np.array([norm,(v*n)@v/norm,(v*O)@(v*O)/norm,a@prop(4)@a/norm])
            x=raw[(raw[:,0]==d)&(raw[:,1]==b)&(raw[:,4]==t)]
            assert np.array_equal(x[:,2],np.arange(16))
            sums=x[:,[3,5,6,7,8,9]]
            N,w,w2,occ,c0,c4=np.vstack([sums.sum(0),sums.sum(0)-sums]).T
            est=np.array([w/N,occ/w,c0/w,c4/w]).T
            se=est[1:].std(0)*np.sqrt(15)
            score=np.max(abs(est[0]-exact)/(se+1e-14))
            checks.append([d,b,t,(w*w/(N*w2))[0],score,*exact,*est[0],*se])
np.savetxt(root/'validation.csv',checks,delimiter=',',fmt='%.11g',comments='',
           header='d,b,T,ess,max_sigma,exactZ,exactn,exactC0,exactC4,Z,n,C0,C4,seZ,sen,seC0,seC4')
print(np.round(np.array(checks)[:,:5],5))
assert max(x[4] for x in checks)<4
