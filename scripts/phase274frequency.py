"""Independent positive and negative momentum resolvents at imaginary frequency."""
from phase274base import root,save,lowest
from phase272ladder import ladder_blocks
import numpy as np
from scipy.sparse.linalg import gmres
from scipy.sparse import eye

rows=[]
for L in [3,4]:
    A,blocks=ladder_blocks(L)
    H,B=blocks(0,1,1)
    E,v=lowest(H)
    v=np.array([b@v for b in B])
    for m in [0,1]:
        for freq in [0.,.5,1.,2.]:
            response=np.zeros((3,3),complex)
            err=0.
            for sign in [1,-1]:
                O,C=blocks(m*sign,-1,1)
                phase=np.exp(2j*np.pi*m*sign*np.arange(L)/L)/np.sqrt(L)
                spin=np.arange(len(B))
                # Construct the two unit link vectors explicitly.
                h=np.zeros((L,3),complex)
                h[:,0]=phase-np.roll(phase,-1)
                h[:,1]=-h[:,0]
                h[:,2]=2*phase
                p=np.zeros_like(h)
                p[:,0]=phase;p[:,1]=-phase;p[:,2]=np.roll(phase,1)-phase
                assert abs(np.vdot(h,p))<1e-10
                fields=[v*(A.F@z.ravel())/np.linalg.norm(z) for z in (h,p)]
                fields.append(sum(1j*phase[j]*(1-2*((spin>>j)&1))[:,None]*v[spin^(1<<j)] for j in range(L)))
                X=np.column_stack([sum(b.getH()@f for b,f in zip(C,x)) for x in fields])
                M=O-(E+1j*sign*freq)*eye(O.shape[0],format='csr')
                R=np.zeros_like(response)
                for i in range(3):
                    y,info=gmres(M,X[:,i],rtol=1e-10)
                    assert info==0
                    err=max(err,np.linalg.norm(M@y-X[:,i]))
                    R[:,i]=X.conj().T@y
                response+=R if sign==1 else R.T
            assert err<1e-8
            if not freq:
                ref=np.loadtxt(root/'matrix.csv',delimiter=',',skiprows=1)
                a=ref[(ref[:,:4]==[L,1,1,m]).all(axis=1)]
                np.testing.assert_allclose(response,(a[:,8]+1j*a[:,9]).reshape(3,3),atol=1e-8)
            for i in range(3):
                for j in range(3):
                    val=response[i,j]
                    rows.append([L,m,freq,i,j,val.real,val.imag,err])
            print(L,m,freq,abs(response[0,2]),abs(response[1,2]),flush=True)
save('frequency','L,m,omega,i,j,real,imag,residual',rows)
