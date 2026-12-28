"""Independent sign-basis check, susceptibility, entropy and clock."""
import numpy as np
from phase271base import Space,cycle,parts,projected,joint,curvature,save

A=Space(cycle(4),np.ones((1,4),int))
N=len(A.v)
I=np.eye(N)
W=np.kron(np.array([[1,1j],[1,-1j]])/np.sqrt(2),I)
rows=[]
for r in [1,.25]:
    H,T=parts(A,r)
    for g in [.25,1,4,1000]:
        direct,reduction,k,err=curvature(H,T,A.v,g)
        h=.001
        approx=np.linalg.eigvalsh(joint(H,T,h,g).toarray())[0]/h**2
        assert abs(approx-k)<2e-6
        for step in [0,1,2]:
            t=step*np.pi/4
            M=joint(H,T,t,g).toarray()
            plus=A.matrix(r,t*(A.h==0)).toarray()
            original=np.block([[plus+g*I,-g*I],[-g*I,plus.conj()+g*I]])
            np.testing.assert_allclose(W@M@W.conj().T,original,atol=1e-11)
            w,V=np.linalg.eigh(M)
            psi=(W@V[:,0]).reshape(2,N)
            rho=psi@psi.conj().T
            assert abs(rho[0,0]-.5)<1e-9
            p=np.linalg.eigvalsh(rho)
            entropy=-p[p>0]@np.log(p[p>0])
            modular=np.log(p[1]/p[0]) if step else np.nan
            lim=np.linalg.eigvalsh(projected(H,T,t).toarray())[0]
            assert -1e-10<w[0]<lim+1e-10
            if g==1000:assert abs(lim-w[0])<.002
            rows.append([r,g,step,w[0],w[1]-w[0],entropy,modular,lim,k,approx,err])
save('square','rate,g,step,E,gap,entropy,modularGap,fastEnergy,quadratic,finiteDiff,residual',rows)
