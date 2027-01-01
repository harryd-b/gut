"""Compare the actual sampled single y-link and occupation to exact open cubes."""
from pathlib import Path
import numpy as np
from phase258ac import basis,parent

root=Path(__file__).resolve().parents[1]/'data'/'phase262'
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
    for b in [.025/8]:
        # Explicit Fourier sums in the two square layers of the open cube.
        f=F.astype(float).T
        S=np.array([f[0]-f[2]-f[8]+f[10],f[1]-f[3]-f[9]+f[11],
                    f[4]-f[5]-f[6]+f[7],-f[1]-f[3]-f[9]-f[11],
                    f[4]+f[5]-f[6]-f[7],f[0]+f[2]+f[8]+f[10]])
        v0=.5895756573
        a0=(np.sqrt(1+2*v0*.625*.025/(.35*4))-1)/(2*v0*16)
        action=b*n+a0*(S*S).sum(0)
        guide=p*np.exp(-action)
        r=1.04*12
        W=np.eye(len(p))
        i,j=edges
        for a,c in [(i,j),(j,i)]:
            rate=np.minimum(1.,2.**(n[a]-n[c]))
            W[a,c]+=rate*np.exp(action[a]-action[c])/r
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
