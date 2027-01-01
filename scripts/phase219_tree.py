"""Neutral Einstein/sigma tree controls and crossed winding matrix elements."""
from itertools import product,combinations
from pathlib import Path
import sys
import numpy as np
from phase161 import save
from phase207 import core,jac,eye,R,rule

eta = np.diag([1.,-1.,-1.,-1.])


def square(p):
    return p @ eta @ p


def current(P):
    # Contravariant dual of three covectors. Overall orientation conventional.
    lower = P @ eta
    return np.array([(-1)**i*np.linalg.det(np.delete(lower,i,axis=1))
                     for i in range(4)])/(2*np.pi**2)


def stress(a,b):
    return np.outer(a,b)+np.outer(b,a)-eta*(a @ eta @ b)


def contact(P,labels):
    # All incoming. Enumerate which two fields belong to one derivative
    # of pi^2 in (partial pi^2)^2/8, with f=1.
    total = 0.
    for i,j in combinations(range(4),2):
        k,l = sorted({0,1,2,3}-{i,j})
        if labels[i]==labels[j] and labels[k]==labels[l]:
            total -= .5*((P[i]+P[j]) @ eta @ (P[k]+P[l]))
    return total


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    cores,rows = [],[]
    r,w = rule(256)
    for d in (2,4,8):
        # Probe both compact supports plus vacuum between them.
        offsets = np.outer(r,[.36,.48,.8])
        x = np.vstack([offsets,offsets+d*eye[2],np.outer(r*d,eye[2])])
        def data(A):
            D = jac(x,eye,.0002)+jac(x-d*eye[2],A,.0002)
            U = core(x,eye)+core(x-d*eye[2],A)-[1,0,0,0]
            rho = -np.linalg.det(np.concatenate([U[...,None],D],axis=-1))/(2*np.pi**2)
            return D.swapaxes(1,2) @ D,4*np.pi*w @ (r*r*rho[256:512])
        G,pos = data(R)
        H,neg = data(-R)
        error = np.max(abs(G-H))
        assert error<1.e-9 and max(abs(1-pos),abs(-1-neg))<1.e-5
        cores.append([d,pos,neg,error])
    for e,mu in product((.025,.05,.1),(-.8,0.,.6,.99,.9999)):
        h = np.sqrt(1-mu**2)
        a,b,c,d = e*np.array([[1,0,0,1],[1,0,0,-1],[1,h,0,mu],[1,-h,0,-mu]])
        P = np.array([a,b,-c,-d])
        s,t,u = square(a+b),square(a-c),square(a-d)
        error = 0.
        for i,j,k,l in product(range(3),repeat=4):
            exact = s*(i==j and k==l)+t*(i==k and j==l)+u*(i==l and j==k)
            error = max(error,abs(contact(P,[i,j,k,l])-exact)/s)
        # Trace-reversed spin-two numerator for distinguishable modes.
        T,S = stress(a,c),stress(b,d)
        grav = np.sum(T*(eta@S@eta))-.5*np.trace(T@eta)*np.trace(S@eta)
        J = current(P[:3])
        trans = np.array([[0,mu,0,-h],[0,0,1,0]])
        amp = np.linalg.norm(trans @ eta @ J)
        expected = 2*e**3*h/(2*np.pi**2)
        assert max(error,abs(grav/(-s*u)-1),abs(amp/expected-1),
                   abs(J @ eta @ d)/e**4,abs(square(d))/s)<1e-8
        rows.append([e,mu,t,contact(P,[0,1,0,1]),error,grav/t,amp,expected])
    save(out,'cores','distance degree_plus degree_minus metric_source_error',cores)
    save(out,'tree','energy cosine t sigma_12_to_12 error tensor_kernel crossed_transverse analytic',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
