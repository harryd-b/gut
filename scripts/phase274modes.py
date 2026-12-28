"""Projected resolvent, spectral residues and response to real static sources."""
import numpy as np
from phase272ladder import ladder_blocks
from phase274base import save,solve,lowest,previous

ref=np.genfromtxt(previous.parent/'phase272/modes.csv',delimiter=',',names=True)
rows=[];mat=[];spectra=[]
for L,step,rates in [(3,0,[1]),(3,1,[.5,1,1.5]),(4,1,[.5,1,1.5]),(5,1,[1])]:
    A,blocks=ladder_blocks(L,step*np.pi/4)
    for g in rates:
        if step:
            H,B=blocks(0,1,g)
            E,y=lowest(H)
            v=np.array([b@y for b in B])
            del H,B
        else:
            E=0.
            v=np.zeros((2**L,len(A.v)))
            v[0]=A.v
        for m in [0,1]:
            H,B=blocks(m,-1,g)
            e,u=lowest(H)
            gap=e-E
            assert gap>0
            q=2*np.pi*m/L
            k=2*np.sin(q/2)
            phase=np.exp(1j*q*np.arange(L))/np.sqrt(L)
            # Unit link-norm gradient and oriented plaquette superposition.
            Q=A.Q.reshape(-1,L,2)
            grad=(Q[:,:,0]-Q[:,:,1])@phase/np.sqrt(2*(2+k*k))
            F=A.F.reshape(-1,L,3)
            curl=(F[:,:,0]-F[:,:,1]-F[:,:,2]+np.roll(F[:,:,2],-1,axis=1))@phase/np.sqrt(2+k*k)
            X=[]
            for field in [grad,curl,None]:
                z=np.zeros(H.shape[0],complex)
                power=0.
                for s,b in enumerate(B):
                    if field is None:
                        vec=sum(1j*phase[j]*(1-2*((s>>j)&1))*v[s^(1<<j)] for j in range(L))
                    else:vec=v[s]*field
                    z+=b.getH()@vec
                    power+=np.vdot(vec,vec).real
                np.testing.assert_allclose(np.vdot(z,z).real,power,atol=1e-9)
                X.append(z)
            del B
            X=np.column_stack(X)
            G=X.conj().T@X
            residue=u.conj()@X
            weights=abs(residue)**2/G.diagonal().real
            R=np.zeros((3,3),complex)
            err=0.
            for j in range(3):
                z,r=solve(H,E,X[:,j])
                R[:,j]=2*(X.conj().T@z)
                err=max(err,r)
            assert np.linalg.norm(R-R.conj().T)<1e-8
            # -q block is conjugated with one extra minus sign per Z insertion.
            parity=np.diag([1,1,-1])
            static=(R+parity@R@parity)/2
            assert np.linalg.eigvalsh(static).min()>0
            corr=abs(static[0,1])/np.sqrt(static[0,0].real*static[1,1].real)
            if step:
                check=ref[(ref['L']==L)&(ref['g']==g)&(ref['m']==m)]
                if len(check):assert abs(gap-check['gap'][0])<1e-8
            row=[L,step,g,m,k,gap,*weights,*static.diagonal().real,corr,err]
            rows.append(row)
            print(np.round(row,6),flush=True)
            for i in range(3):
                for j in range(3):
                    a=R[i,j];b=static[i,j];c=residue[i].conjugate()*residue[j]
                    mat.append([L,step,g,m,i,j,a.real,a.imag,b.real,b.imag,c.real,c.imag])
            del H,X
        save('modes','L,step,g,m,k,gap,gradWeight,curlWeight,Zweight,gradChi,curlChi,Zchi,mixing,residual',rows)
        save('matrix','L,step,g,m,i,j,forwardRe,forwardIm,staticRe,staticIm,poleRe,poleIm',mat)
