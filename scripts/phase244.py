"""Common-clock tests. All numbers are dimensionless model controls."""
import csv
from pathlib import Path
import numpy as np
from phase207 import eye, rule
from phase211_bracket import twist

OUT=Path(__file__).resolve().parents[1]/'data'/'phase244'


def save(name,header,rows):
    with (OUT/name).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def shapes(n,scale,sign,shear):
    # Polar quadrature. Measure B by replacing one column at a time,
    # then compare to the invariant obtained from tangent derivatives.
    r,w=rule(n)
    t,v=rule(12)
    z=2*t-1
    az=np.arange(8)*np.pi/4
    q=np.outer(np.sqrt(1-z*z),np.exp(1j*az))
    dirs=np.stack([q.real,q.imag,np.broadcast_to(z[:,None],q.shape)],axis=-1)
    x=scale*r[:,None,None,None]*dirs
    vol=4*np.pi*scale**3*np.outer(w*r*r,v)[:,:,None]/len(az)
    def field(y):
        return twist(y/scale,shear,0.)*np.array([1,sign,sign,sign])
    h=scale*.01/n
    U=field(x)
    D=np.stack([(field(x+h*a)-field(x-h*a))/(2*h) for a in eye],axis=-1)
    M=np.concatenate([U[...,None],D],axis=-1)
    rho=-np.linalg.det(M)/(2*np.pi**2)
    B2=[]
    for i in range(3):
        b=0.
        for e in np.eye(4):
            P=M.copy()
            P[...,1+i]=-e
            b=b+(np.linalg.det(P)/(2*np.pi**2))**2
        B2.append(np.sum(vol*b))
    D-=U[...,None]*np.sum(D*U[...,None],axis=-2,keepdims=True)
    G=D.swapaxes(-1,-2)@D
    area=.5*np.sum(vol*(np.trace(G,axis1=-2,axis2=-1)**2-(G*G).sum((-2,-1))))
    np.testing.assert_allclose(sum(B2)*(2*np.pi**2)**2,area,rtol=1e-10)
    assert abs(np.sum(vol*rho)-sign)<2e-5
    return np.sum(vol*rho),area,np.array(B2),rho,vol


def response():
    rows=[]
    for n in (128,256):
        for R in (.5,1.,2.,4.):
            for sign in (-1,1):
                for shear in (0.,2.):
                    charge,area,b,rho,w=shapes(n,R,sign,shear)
                    if shear==0:
                        ref=rho
                        np.testing.assert_allclose(b,b.mean(),rtol=1e-5)
                    err=np.sum(w*abs(rho-ref))
                    assert err<2e-5
                    for a in (R,2*R):
                        # g=s on [-a,a], linear ramp to zero by +/-2a.
                        line=4*a
                        for axis,i in [('x',0),('z',2),('mean',None)]:
                            value=b.mean() if i is None else b[i]
                            rows.append([n,R,sign,shear,a,axis,charge,err,area,
                                         value,line,value/line])
    save('response.csv','nodes R sign shear a axis degree density_L1 area sigma line ratio',rows)
    for r in rows:
        if r[0]==256 and r[2]==1 and r[4]==r[1] and r[5]=='mean':
            print(r[1],r[3],r[-3:])


def clock():
    # Dimensionless common Hamiltonian, two separation labels and one wave.
    # An opposite pair has P_cross=-1/(2d), omitting identical self energies.
    rows=[]
    for d in (2.,4.,8.):
        for weight in (.5,1.,2.):
            for beta in (.75,1.5):
                omega=1/d
                levels=np.arange(6)
                H=np.diag((omega*levels[None,:]-weight/(2*np.array([d,2*d])[:,None])).ravel())
                p=np.exp(-beta*H.diagonal())
                Z=p.sum()
                K=np.diag(-np.log(p/Z))
                move=np.kron(np.array([[0.,0.],[1.,0.]]),np.eye(len(levels)))
                raise_wave=np.kron(np.eye(2),np.diag(np.sqrt(levels[1:]),-1))
                def rate(A):
                    comm=K@A-A@K
                    x=np.vdot(A,comm)/np.vdot(A,A)
                    np.testing.assert_allclose(comm,x*A,atol=1e-13)
                    return x
                gap,wave=rate(move),rate(raise_wave)
                assert abs(gap/wave-weight/4)<1e-12
                np.testing.assert_allclose(K-beta*H,np.log(Z)*np.eye(len(p)),atol=1e-13)
                rows.append([d,weight,beta,gap,wave,gap/wave,2*gap/wave])
    save('clock.csv','d weight beta separation_rate wave_rate ratio model_alpha',rows)


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    response()
    clock()
