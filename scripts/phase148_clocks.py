"""Finite modular controls with fixed local marginals."""
from pathlib import Path
import numpy as np
import csv,sys


def run(folder):
    folder.mkdir(exist_ok=True,parents=True)
    D=np.diag([.75,.25])
    I=np.eye(2)
    X=I[::-1]
    Y=np.array([[0,-1j],[1j,0]])
    E=np.array([[0,1],[0,0]])
    P=np.kron(D,D)
    v=np.sqrt([.75,0,0,.25])
    T=np.outer(v,v)
    S=np.kron(X,X)-np.kron(Y,Y)
    sat=sum(np.kron(d,d) for d in [D+np.sqrt(3)/4*X,D-np.sqrt(3)/4*X])/2
    cases={'product':P,'classical':np.diag([10,2,2,2])/16,'pure':T,
           'noisy':.9*T+.1*P,'saturating':sat}
    with (folder/'clocks.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('case s ppt_min S spread restriction_gap stationary_error'.split())
        for name,r in cases.items():
            a=r.reshape(2,2,2,2)
            for i in [0,1]:
                np.testing.assert_allclose(a.trace(axis1=i,axis2=i+2),D,atol=1e-14)
            ppt=np.linalg.eigvalsh(a.transpose(0,3,2,1).reshape(4,4))[0]
            witness=np.trace(r@S).real
            assert (ppt< -1e-10)==(abs(witness)>.75+1e-10)==(name in ('pure','noisy'))
            w,u=np.linalg.eigh(r)
            if w.min()<1e-12:
                out.writerow([name,'',ppt,witness,'','',''])
                continue
            for s in [0,.37,1,np.pi/(2*np.log(3))]:
                U=(u*w**(1j*s))@u.T
                A=U@np.kron(E,I)@U.conj().T
                local=A.reshape(2,2,2,2).trace(axis1=1,axis2=3)/2
                spread=np.linalg.norm(A-np.kron(local,I))
                gap=np.linalg.norm(A-3**(1j*s)*np.kron(E,I))
                err=np.linalg.norm(U@r@U.conj().T-r)
                assert err<1e-12 and ((gap<1e-12 and spread<1e-12) if not s or name=='product' else spread>1e-5)
                if name=='classical':
                    np.testing.assert_allclose(A,np.kron(E,np.diag([5**(1j*s),1])),atol=1e-12)
                out.writerow([name,s,ppt,witness,spread,gap,err])


if __name__=='__main__':
    run(Path(sys.argv[1]))
