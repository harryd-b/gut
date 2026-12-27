"""Boundary ambiguity, information and modular consistency."""
from pathlib import Path
import csv
import numpy as np
from scipy.special import expit,roots_legendre,xlogy
from scipy.linalg import expm,logm

out=Path(__file__).resolve().parents[1]/'data'/'phase254'
out.mkdir(parents=True,exist_ok=True)
pi=np.pi


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def fillings():
    for N in (96,192):
        u,w=roots_legendre(N)
        # Step on .2 < r < .7, flat at both ends.
        S=expit(2*u/(1-u*u))
        dS=S*(1-S)*2*(1+u*u)/(1-u*u)**2
        for beta in (0.,pi/3,pi/2):
            db=.22
            x,v=roots_legendre(48)
            flux=db/2*(v@(2/pi*np.sin(beta+db*(x+1)/2)**2))
            for m in (-1,0,1,2):
                def inside(a):
                    F=m*pi+(a-m*pi)*S
                    return -2/pi*(w@(np.sin(F)**2*(a-m*pi)*dS))
                start=inside(beta)
                end=inside(beta+db)
                fraction=-(beta-.5*np.sin(2*beta))/pi
                assert abs(start-m-fraction)<1e-9
                assert abs(end-start+flux)<1e-9
                yield N,beta,m,start,fraction,flux,end,end+flux


def mutual(P):
    ref=np.outer(P.sum(1),P.sum(0))
    return xlogy(P,P/ref).sum()/np.log(2)


def bits():
    for n in (2,3,5,17):
        for e in (0.,.01,.1,.25,1-1/n):
            channel=(1-e)*np.eye(n)+e/(n-1)*(1-np.eye(n))
            I=mutual(channel/n)
            bound=np.log2(n)+(xlogy(1-e,1-e)+xlogy(e,e/(n-1)))/np.log(2)
            assert abs(I-bound)<1e-12
            yield n,e,I,np.log2(n)-I,bound


def nesting():
    # Inner direct sum of three M2 blocks embedded diagonally in
    # nine outer M4 blocks. All weights strictly positive.
    tau=np.array([[.65,.14],[.14,.35]])
    eta=np.diag([.2,.8])
    A=np.array([[.3,1j],[-1j,-.4]])
    inner=np.kron(A,np.eye(2))
    for t in (-.7,.1,1.):
        def flow(rho,M):
            U=expm(1j*t*logm(rho))
            return U@M@U.conj().T
        expected=np.kron(flow(tau/3,A),np.eye(2))
        change=np.linalg.norm(expected-inner)
        assert change>.01
        for e in (.01,.1,.4,2/3):
            P=((1-e)*np.eye(3)+e/2*(1-np.eye(3)))/3
            defect=0.
            for p in P.ravel():
                rho=p*np.kron(tau,eta)
                assert min(np.linalg.eigvalsh(rho))>0
                defect=max(defect,np.linalg.norm(flow(rho,inner)-expected))
            assert defect<1e-12
            yield t,e,mutual(P),change,defect


if __name__=='__main__':
    save('fillings','order beta label initial fractional_representative outward_flux final recovered_initial',fillings())
    save('bits','labels error mutual_bits conditional_bits fano_floor',bits())
    save('nesting','time mismatch mutual_bits observable_change flow_defect',nesting())
