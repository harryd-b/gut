"""Phase 156. Exact current benchmark and explicitly separate Dirac controls."""
import csv
from math import pi, sqrt, cos, sin, factorial
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaincc, jn_zeros

h, e, c = 6.62607015e-34, 1.602176634e-19, 299792458.
hb = h/(2*pi)
sigma = np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
alpha = np.array([np.kron(sigma[0],x) for x in sigma])
beta = np.kron(sigma[2],np.eye(2))


def check(ok, *data):
    if not ok:
        raise ValueError(data)


def save(out, name, columns, rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def current(out):
    rows = []
    limit = jn_zeros(0,1)[0]**2/8
    prior = np.inf
    for n in (8,32,128,512):
        vals,U = eigh_tridiagonal(np.arange(n)+.5,-np.arange(1,n)/2)
        weights = U[0]**2
        avg = weights@vals
        var = weights@((vals-avg)**2)
        check(0<vals[0]<prior and max(abs(avg-.5),abs(var-.25))<1e-10,n)
        prior = vals[0]
        rows.append([n,prior,n*prior,limit,avg,var])
    check(abs(n*prior/limit-1)<.005,prior)
    save(out,'edge','N least scaled limit mean variance',rows)
    rows = []
    for a in range(3):
        for s in (.5,1,2,4,8):
            def density(y):
                return y**(2*a)*np.exp(-y)/factorial(2*a)
            norm = quad(density,0,80,epsabs=1e-13,epsrel=1e-13)[0]
            mean = quad(lambda y:y*density(y)/(2*s),0,80,epsabs=1e-13,epsrel=1e-13)[0]
            target = (2*a+1)/(2*s)
            tail = gammaincc(2*a+2,80)
            check(tail<1e-20 and abs(norm-1)<1e-10 and abs(mean/target-1)<1e-10,a,s)
            rows.append([a,s,norm,mean,target,tail])
    save(out,'profiles','a s norm mean target max_tail_fraction',rows)


def loops(out):
    rows = []
    for k in (0,1,3):
        sphere = k>0
        def density(t):
            return k*sin(t)/2 if sphere else 2*t/(1-t*t)**2
        for t in ((.1,pi/3,pi/2) if sphere else (.1,.5,.8)):
            flux = k*(1-cos(t))/2 if sphere else t*t/(1-t*t)
            integrated = quad(density,0,t,epsabs=1e-13,epsrel=1e-13)[0]
            total = quad(density,0,pi)[0] if sphere else None
            check(abs(integrated-flux)<1e-10 and (not sphere or abs(total-k)<1e-10),t)
            prev = np.inf
            for n in (2048,8192):
                z = np.exp(2j*pi*np.arange(n)/n)
                link = z.conj()*np.roll(z,-1)
                overlap = ((cos(t/2)**2+sin(t/2)**2*link)**k if sphere else
                           (1-t*t)/(1-t*t*link))
                phase = np.angle(overlap).sum()
                err = abs(phase-2*pi*flux)
                check(err<prev or err<1e-10,n,k,t)
                prev = err
                rows.append(['sphere' if sphere else 'disk',k if sphere else '',t,n,
                             phase,2*pi*integrated,err,total])
            check(err<1e-4,k,t,err)
    save(out,'loops','space degree coordinate links phase_rad curvature_integral error total_degree',rows)


def kinetic(out):
    rows, tensors = [], []
    axes = list(np.eye(3))+[np.array([1.,2.,3.])/sqrt(14)]
    for E0 in (1.,2.):
        def branch(p):
            H = E0*beta+np.einsum('i,ijk->jk',p,alpha)
            eig,V = np.linalg.eigh(H)
            residual = np.linalg.norm(H@V-V*eig)/E0
            invariant = np.max(abs(eig**2-p@p-E0**2))/E0**2
            check(max(residual,invariant)<1e-12,p)
            return eig[2:].mean(),residual,invariant
        zero = branch(np.zeros(3))[0]
        for tag,d in zip(('x','y','z','123'),axes):
            for r in (.001,.01,.2,1.):
                for sign in (-1,1):
                    rows.append([E0,tag,sign*r,*branch(E0*sign*r*d)])
        for step in (.01,.001):
            delta = E0*step
            D = np.eye(3)*delta
            T = np.empty((3,3))
            for i,x in enumerate(D):
                for j,y in enumerate(D):
                    if i==j:
                        diff = branch(x)[0]+branch(-x)[0]-2*zero
                    else:
                        diff = sum(a*b*branch(a*x+b*y)[0] for a in (-1,1) for b in (-1,1))/4
                    T[i,j] = E0*diff/delta**2
            err = np.max(abs(T-np.eye(3)))
            check(step>.001 or err<1e-6,T)
            tensors.append([E0,step,*T.flatten(),err])
    save(out,'momenta','input_MeV direction pc_over_rest E_MeV residual invariant_error',rows)
    save(out,'inertia','input_MeV step xx xy xz yx yy yz zx zy zz error',tensors)
    return {row[0]:row[0]/row[2] for row in tensors if row[1]==.001}


def field(out,inertia):
    rows, scores = [], []
    # CODATA 2022 targets only. These do not enter the Hamiltonian.
    target_E, target_S, target_g = .51099895069, 2*9.2847646917e-24, 2.00231930436092
    for E0 in (1.,2.):
        mass = E0*1e6*e/c**2
        for kappa in (0.,.25):
            slopes = []
            for axis,mat in zip('xyz',sigma):
                _,V = np.linalg.eigh(mat)
                for b in (-1e-4,1e-4,-1e-6,1e-6):
                    B = b*mass**2*c**2/(e*hb)
                    H2 = (1+abs(b))*np.eye(2)+b*mat
                    projected = V.conj().T@H2@V
                    check(abs(projected[0,1])<1e-12,axis)
                    down,up = np.sqrt(np.diag(projected).real)
                    split = (up-down+kappa*b)*E0*1e6*e
                    slope = split/B
                    rows.append([E0,kappa,axis,b,B,split,slope,slope/h])
                    if abs(b)==1e-6:
                        check(abs(slope*mass/(e*hb*(1+kappa))-1)<2e-6,axis)
                        slopes.append(slope)
            S = np.mean(slopes)
            g = 2*mass*S/(e*hb)
            scores.append([E0,kappa,S,S/h,g,g*inertia[E0]/E0,
                           E0/target_E,S/target_S,g/target_g])
    save(out,'field','input_MeV kappa axis b tesla signed_split_J slope_J_T Hz_T',rows)
    save(out,'controls','input_MeV kappa slope_J_T Hz_T g_rest g_inertia E_ratio S_ratio g_ratio',scores)


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    current(out)
    loops(out)
    field(out,kinetic(out))
