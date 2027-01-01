"""Phase 160. The free wave, the gravitational interaction and the charged control."""
import csv
import importlib
from itertools import combinations, permutations
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.special import erf

pi = np.pi
build = importlib.import_module('phase159_event').build


def check(ok, data):
    if not ok:
        raise ValueError(data)


def save(out,name,columns,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def measure(k,H,angle=0.):
    w = np.linalg.norm(k,axis=1)
    n = k/w[:,None]
    x = np.cross(n,[0,1,0])
    x /= np.linalg.norm(x,axis=1)[:,None]
    y = np.cross(n,x)
    e = (x+1j*y)*np.exp(1j*angle)/np.sqrt(2)
    T = e[:,:,None]*e[:,None,:]
    inner = lambda U,V: np.einsum('ijk,ijk->i',U.conj(),V)
    plus = w*abs(inner(T,H))**2
    minus = w*abs(inner(T.conj(),H))**2
    D = sum(plus-minus)
    curl = 1j*np.cross(k[:,None,:],H,axis=2)
    check(abs(sum(inner(H,curl))-D)<1e-10,D)
    check(np.max(abs(plus+minus-w*inner(H,H)))<1e-10,D)
    P = (plus+minus)@k
    E = (plus+minus)@w
    mass = np.sqrt(max(0.,E*E-P@P))
    return np.array([sum(plus),sum(minus),D,E,*P,mass])


def waves(out):
    rows,scales = [],[]
    for c in (0,-11/19):
        k,T = build(c)
        w = np.linalg.norm(k,axis=1)
        H = 2*T/w[:,None,None]**2
        base = measure(k,H)
        print(len(k),base)
        for t in (-.1,-.001,0,.001,.1):
            h = H*np.exp(-1j*w*t)[:,None,None]
            for label,p,f,expected in [
                ('free',k,h,base),('basis',k,h,base),
                ('swap',k,h.conj(),base[[1,0,2,3,4,5,6,7]]*[1,1,-1,1,1,1,1,1]),
                ('parity',-k,h,base[[1,0,2,3,4,5,6,7]]*[1,1,-1,1,-1,-1,-1,1])]:
                result = measure(p,f,.39 if label=='basis' else 0)
                check(max(abs(result-expected))<1e-10,(label,result,expected))
                rows.append([len(k),t,label,*result])
        for L in (.25,.5,1,2,4,16):
            # Fourier coefficients include square root of the integration volume.
            v = measure(k/L,H*np.sqrt(L))
            check(max(abs(v[:3]-base[:3]))<1e-10 and
                  max(abs(L*v[3:]-base[3:]))<1e-10,v)
            scales.append([len(k),L,v[2],v[3],v[-1],v[2]/v[-1]])
    save(out,'circulation','waves t operation Nplus Nminus D E Px Py Pz mass',rows)
    save(out,'dilation','waves L D E mass D_over_mass',scales)
    tests = []
    for theta in (0,pi/3,pi/2,pi):
        k = np.array([[0.,0.,1.],[np.sin(theta),0.,np.cos(theta)]])
        x = np.cross(k,[0,1,0])
        e = (x+1j*np.cross(k,x))/np.sqrt(2)
        H = e[:,:,None]*e[:,None,:]
        for tag,h in [('same',H),('balanced',np.array([H[0],H[1].conj()]))]:
            v = measure(k,h)
            check(abs(v[-1]-2*np.sin(theta/2))<1e-10 and
                  abs(v[2]-(2 if tag=='same' else 0))<1e-10,v)
            tests.append([theta,tag,*v])
    save(out,'pairs','angle helicities Nplus Nminus D E Px Py Pz mass',tests)


def scattering(out):
    rows = []
    for tag in ('equal','345'):
        for tilt in (0.,.31,.73):
            axis = np.array([np.sin(tilt),0,np.cos(tilt)])
            tri = np.array([[1,0,0],[-.5,np.sqrt(.75),0],[-.5,-np.sqrt(.75),0]]) if tag=='equal' else np.array([[3,0,0],[0,4,0],[-3,-4,0]])
            v = np.vstack((axis,-axis,2*tri/np.linalg.norm(tri,axis=1).sum()))
            e = np.linalg.norm(v,axis=1)
            signs = np.array([-1,-1,1,1,1])
            p = signs[:,None]*np.column_stack((e,v))
            s = 2*(np.outer(p[:,0],p[:,0])-p[:,1:]@p[:,1:].T)
            check(max(abs(p.sum(axis=0)))<1e-10 and max(abs(s.diagonal()))<1e-10,p)
            # All-outgoing real null spinors with incoming signs on dotted spinors.
            spin = []
            for E,(x,y,z) in zip(e,v):
                if z>=0:
                    spin.append([np.sqrt(E+z),(x+1j*y)/np.sqrt(E+z)])
                else:
                    spin.append([(x-1j*y)/np.sqrt(E-z),np.sqrt(E-z)])
            u,vv = np.array(spin).T
            A = np.outer(u,vv)-np.outer(vv,u)
            B = A.conj()*np.outer(signs,signs)
            check(np.max(abs(A*B-s))<1e-10,A)
            ids = range(5)
            # Hodges reduced determinant, generic reference spinors.
            f = (u+(.17+.37j)*vv)*(u+(.47-.23j)*vv)
            M = np.divide(B,A,out=np.zeros_like(A),where=~np.eye(5,dtype=bool))
            np.fill_diagonal(M,-(M@f)/f)
            determinants = []
            for i,j,l in combinations(ids,3):
                r = [m for m in ids if m not in (i,j,l)]
                det = np.linalg.det(M[np.ix_(r,r)])
                determinants.append(A[0,1]**8*det/(A[i,j]*A[j,l]*A[l,i])**2)
            def amp(*order):
                return A[0,1]**4/np.prod([A[q,order[(i+1)%5]] for i,q in enumerate(order)])
            klt = []
            for a,b,c,d,h in permutations(ids):
                klt.append(s[a,b]*s[c,d]*amp(a,b,c,d,h)*amp(b,a,d,c,h)
                           +s[a,c]*s[b,d]*amp(a,c,b,d,h)*amp(c,a,d,b,h))
            ref = abs(determinants[0])
            error = max(abs(np.abs(determinants+klt)-ref))/max(1.,ref)
            check(error<1e-8,(tag,tilt,ref,error))
            rows.append([tag,tilt,ref,abs(klt[0]),error,2,3])
    print(rows)
    save(out,'scattering','triangle tilt Hodges_abs KLT_abs spread D_in D_out',rows)


def charged(out):
    rows = []
    integrate = lambda f: quad(f,0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
    for R in (.25,.5,1,2,4,16):
        for sign in (-1,1):
            def density(r):
                return np.exp(-(r/R)**2)/(np.sqrt(pi)*R)**3
            def flux(r):
                u = r/R
                return sign*(erf(u)-2*u*np.exp(-u*u)/np.sqrt(pi))
            grad = integrate(lambda r:4*pi*r*r*density(r)*(r/R)**2/R)
            time = integrate(lambda r:4*pi*r*r*density(r)/(4*R))
            em = integrate(lambda r:flux(r)**2/(8*pi*r*r))
            mass = grad+time+em
            check(max(abs(np.array([grad,time,em])*R/[1.5,.25,1/(4*pi*np.sqrt(2*pi))]-1))<1e-8,mass)
            for x in (1,2,4,8):
                r = x*R
                q = sign*quad(lambda y:4*pi*y*y*density(y),0,r)[0]
                check(abs(q/flux(r)-1)<1e-8,q)
                rows.append([R,sign,x,q,flux(r)/(4*pi*r*r),grad,time,em,mass,sign/mass])
    save(out,'charged','width sign r_over_width flux radial_field grad kinetic EM mass Q_over_mass',rows)


if __name__=='__main__':
    out = Path(sys.argv[1])
    out.mkdir(exist_ok=True,parents=True)
    waves(out)
    scattering(out)
    charged(out)
