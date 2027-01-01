"""Complete matter square. Cycle obstruction, flux brackets and unitary evolution."""
from phase270base import Space,cycle,save,root
import numpy as np
from scipy.linalg import expm
A=Space(cycle(4),np.ones((1,4),int))
assert len(A.v)==35
F=A.F
D=np.diag(F[:,0].astype(float))
U=np.zeros_like(D)
i,j=A.i[A.h==0],A.j[A.h==0]
U[j,i]=1.
B=(U-U.T)/(2j)
C=(U+U.T)/2
np.testing.assert_allclose(D@B-B@D,-1j*C)
assert np.trace(D@B-B@D)==0
# Link moves round the square and then the reverse direct step.
indices=[np.flatnonzero(np.all(F==(np.arange(4)<m),axis=1))[0] for m in range(5)]
rows=[];levels=[];response=[];clock=[]
for rate in [1.,.25]:
    base=A.matrix(rate).toarray()
    w0,R0=np.linalg.eigh(base)
    ref=np.loadtxt(root.parent/'phase269/square.csv',delimiter=',',skiprows=1)
    ref=ref[ref[:,0]==(2 if rate==1 else 3)]
    np.testing.assert_allclose(w0,np.repeat(ref[:,2],ref[:,3].astype(int)),atol=1e-8)
    def ham(t):
        return A.matrix(rate,t*(A.h==0)).toarray()
    def energy(t):
        return np.linalg.eigvalsh(ham(t))[0]
    for t in [0,.001,.01,np.pi/4,np.pi/2,np.pi,-np.pi/4,-np.pi/2,2*np.pi]:
        f=t*(A.n+.3*A.N)
        pure=A.matrix(rate,f[A.j]-f[A.i]).toarray()
        W=np.diag(np.exp(1j*f))
        np.testing.assert_allclose(pure,W@base@W.conj().T,atol=1e-12)
        H=ham(t)
        phase=1
        for a,b in zip(indices,indices[1:]+indices[:1]):
            phase*=-H[b,a]/abs(H[b,a])
        assert abs(phase-np.exp(-1j*t))<1e-12
        w,R=np.linalg.eigh(H);v=R[:,0]
        np.testing.assert_allclose(H.conj(),ham(-t),atol=1e-12)
        np.testing.assert_allclose(w,np.linalg.eigvalsh(ham(-t)),atol=1e-12)
        if abs(phase-1)>1e-7:assert w[0]>0
        # Hellmann-Feynman derivative at nondegenerate levels.
        h=1e-5
        current=np.vdot(v,((ham(t+h)-ham(t-h))/(2*h))@v).real
        fd=(energy(t+h)-energy(t-h))/(2*h)
        if w[1]-w[0]>1e-6:assert abs(current-fd)<1e-8
        X=np.column_stack([D@v,B@v,A.N*v])
        X-=np.outer(v,v.conj()@X)
        amp=R.conj().T@X
        for m,gap in enumerate(w-w[0]):
            levels.append([rate,t,m,gap,*abs(amp[m])**2])
        for time in [.25,1,2,4]:
            Y=expm(-1j*time*(H-w[0]*np.eye(len(H))))@X
            T=X.conj().T@Y
            np.testing.assert_allclose(T,amp.conj().T@(np.exp(-1j*time*(w-w[0]))[:,None]*amp),atol=1e-11)
            response.append([rate,t,time,T[0,0].real,T[0,0].imag,T[0,1].real,T[0,1].imag])
        rows.append([rate,t,w[0],w[1]-w[0],current,fd,np.vdot(v,C@v).real,
                     np.vdot(v,B@v).real,np.vdot(v,(U.T@U)@v).real,np.linalg.norm(pure-W@base@W.conj().T)])
    # Same H, same exact unitary path, arbitrary faithful Gibbs clock scale.
    H=ham(np.pi/4);w,R=np.linalg.eigh(H)
    for beta in [.5,1,2]:
        p=np.exp(-beta*w);p/=p.sum()
        rho=(R*p)@R.conj().T
        K=(R*(-np.log(p)))@R.conj().T
        grad=1j*(K@D-D@K)
        speed=np.trace(rho@grad@grad).real**.5
        T=expm(1j*K);V=expm(1j*beta*H)
        err=np.linalg.norm(T@D@T.conj().T-V@D@V.conj().T)
        assert err<1e-10
        clock.append([rate,beta,np.linalg.norm(H@rho-rho@H),beta*(w[1]-w[0]),speed,err])
save('square','rate,theta,E,gap,derivative,finiteDifference,meanCosine,meanSine,forward,pureError',rows)
save('squarelevels','rate,theta,index,gap,flux,loop,number',levels)
save('realtime','rate,theta,t,ReDD,ImDD,ReDB,ImDB',response)
save('gibbs','rate,beta,stationarity,modularGap,speed,error',clock)
print(np.array(rows)[:6,:7])
