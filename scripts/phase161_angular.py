"""Supplementary angular Hessian with the electrostatic constraint eliminated."""
from pathlib import Path
import sys
import importlib
import numpy as np
from scipy.integrate import cumulative_simpson, solve_bvp
from scipy.linalg import eigvalsh

model = importlib.import_module("phase161")


def test(l,n,y,F,V):
    L = l*(l+1)
    x = np.exp(y)
    h = (y[-1]-y[0])/(len(y)-1)
    weights = np.full(len(y),2*h/3)
    weights[1::2] *= 2
    weights[[0,-1]] *= .5
    q = model.charge(F)
    p = model.qp(F)
    pp = -2*np.sin(2*F)/np.pi
    s = np.sin(F)
    W = 2*np.cos(2*F)+q*pp/x**2
    if n==0:
        # Infinitesimal translation, a zero mode on the unbounded interval.
        A = (V/x)[:,None]
        Ay = ((np.sin(2*F)+q*p/x**2-2*V)/x)[:,None]
        B = (1/x)[:,None]
        By = -B
    else:
        centers = np.linspace(-6,3,n)
        width = .85*(centers[1]-centers[0])
        z = (y[:,None]-centers)/width
        G = np.exp(-.5*z*z)
        # Enforce zero endpoints.
        win = (y-y[0])*(y[-1]-y)
        dwin = y[-1]+y[0]-2*y
        D = G*(dwin[:,None]-win[:,None]*z/width)
        G *= win[:,None]
        zero = np.zeros_like(G)
        A = np.hstack((G,zero))/np.sqrt(x[:,None])
        Ay = np.hstack((D,zero))/np.sqrt(x[:,None])-A/2
        B = np.hstack((zero,G))/(np.sqrt(L*x)*s)[:,None]
        By = np.hstack((zero,D))/(np.sqrt(L*x)*s)[:,None]-(.5+V/np.tan(F))[:,None]*B

    def gram(a,w,b):
        return a.T@((weights*w)[:,None]*b)

    H = gram(Ay,x,Ay)+gram(A,x*(L+W),A)
    H += L*(gram(By,x*s*s,By)+(L-2)*gram(B,x*s*s,B))
    cross = gram(A,-L*x*(np.sin(2*F)+q*p/x**2),B)
    H += cross+cross.T
    # Multipole of the first-order charge per log radius.
    rho = p[:,None]*Ay+(pp*V)[:,None]*A-L*(p*V)[:,None]*B
    inside = cumulative_simpson((x**l)[:,None]*rho,dx=h,axis=0,initial=0)
    C = 2*gram(rho,x**(-l-1),inside)/(2*l+1)
    mass = gram(A,x,A)+L*gram(B,x*s*s,B)
    total = H+(C+C.T)/2
    eig = eigvalsh(total,mass)
    if n==0:
        return [l,n,len(y),eig[0],H[0,0],C[0,0]]
    return [l,n,len(y),eig[0],eigvalsh(H,mass)[0],eigvalsh((C+C.T)/2,mass)[0]]


def main(out):
    sol = solve_bvp(model.rhs,model.boundary,
                    (z:=np.linspace(np.log(1e-7),np.log(1000),701)),
                    model.trial(np.exp(z)/.45),tol=1e-9,max_nodes=50000)
    if not sol.success:
        raise ValueError(sol.message)
    rows = []
    for count in (4001,8001):
        y = np.linspace(z[0],z[-1],count)
        F,V = sol.sol(y)
        rows.append(test(1,0,y,F,V))
        print('translation',rows[-1])
        for l in (1,2,3,4,6,8):
            for n in (12,24,40):
                rows.append(test(l,n,y,F,V))
            print(l,rows[-1][3:])
    model.save(out,'angular','ell basis grid minimum local_check Coulomb_check',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
