"""Verify the response with external charges in place, beta=1."""
from phase276base import *
from scipy.special import logsumexp
ref=read('thermal')
rows=[]
for L in [2,3]:
    I=np.eye(2*L,dtype=int)
    for j in range(1,2*L):
        r=ref[(ref['L']==L)&(ref['end']==j)&(ref['step']==1)&(ref['g']==1)&(ref['beta']==1)][0]
        energy=[]
        for sign in [-1,1]:
            A,H=model(L,s=I[0]+sign*I[j])
            w,V=np.linalg.eigh(H.toarray())
            energy.append(w[0])
            p=np.exp(-w-logsumexp(-w))
            prob=((V**2)@p).reshape(-1,len(A.v)).sum(0)
            q=A.Q[:,[0,j]].astype(float)
            q-=prob@q
            q/=np.sqrt(prob@(q*q))
            a,b=[V.T@(np.tile(x,2**A.p)[:,None]*V) for x in q.T]
            # Independent transition sum using the antisymmetric Boltzmann difference.
            z=np.exp(-1j*np.outer(w,times))
            Y=((z.conj()*(((p[:,None]-p[None,:])*a*b)@z)).sum(0))
            assert max(abs(Y.real))<1e-10
            a0=arrivals(abs(Y.imag))
            if L==2:
                from scipy.linalg import expm
                U=expm(1j*H.toarray()*times[200])
                B=U@np.diag(np.tile(q[:,1],2**A.p))@U.conj().T
                A0=np.diag(np.tile(q[:,0],2**A.p))
                rho=(V*p)@V.T
                check=np.trace(rho@(B@A0-A0@B))
                assert abs(check-Y[200])<1e-10
            rows.append([L,j,sign,w[0],r['odd'],r['t20'],*a0,r['odd']*a0[2]])
        assert abs((energy[1]-energy[0])/2-r['odd'])<1e-10
        print(L,j,rows[-2][8],rows[-1][8],flush=True)
save('charged','L,end,sign,E,odd,vacuumT20,peak,t05,t20,t50,tAbs,gridError,tShort,phase',rows)
