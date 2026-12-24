"""An exact positive-frequency tensor-wave event on a periodic three-torus."""
import csv
from pathlib import Path
import sys
import numpy as np

pi = np.pi
eye = np.eye(3)
a = np.diag([1.,-1.,0])
b = np.array([[0,1.,0],[1.,0,0],[0.,0.,0.]])
detectors = np.stack((a,b))/2


def build(c):
    # Detector coefficients for the positive-frequency tidal tensor.
    raw = [(0,0,3,0,3+1j),(0,0,4,0,-1)]
    for s in (-1,1):
        raw.extend([(s,0,3,s/(2j),-(1+1j)/2),(0,s,3,s/2,-.5)])
        if c:
            raw.extend([(2*s,0,3,c*s/(2j),0),(0,2*s,3,c*s/2,0)])
    k,E = [],[]
    for x,y,z,f,g in raw:
        p = np.array([x,y,z])
        P = eye-np.outer(p,p)/(p@p)
        projected = [P@T@P-.5*P*np.trace(P@T) for T in (a,b)]
        response = np.einsum('aij,bij->ab',detectors,projected)
        coeff = np.linalg.solve(response,[f,g])
        k.append(p)
        E.append(np.einsum('a,aij->ij',coeff,projected))
    return np.array(k),np.array(E)


def run(c):
    k,E = build(c)
    w = np.linalg.norm(k,axis=1)
    H = 2*E/w[:,None,None]**2
    trace = max(abs(np.trace(E,axis1=-2,axis2=-1)))
    longitudinal = np.max(abs(np.einsum('ni,nij->nj',k,E)))
    zero = np.max(abs(np.sum(E,axis=0)))
    D = np.einsum('aij,nij->na',detectors,E)
    deriv = 1j*D.T@np.column_stack((k,-w))
    J = np.array([deriv[0].real,deriv[0].imag,deriv[1].real,deriv[1].imag])
    det = np.linalg.det(J)
    if max(trace,longitudinal,zero if c else 0,abs(det-(3-np.sqrt(10))*(1+2*c)**2))>1e-12:
        raise ValueError((trace,longitudinal,zero,J))
    print('trace divergence origin determinant',trace,longitudinal,zero,det)
    rows = []
    # Local index at t=0 fixes the jump for the modified wave.
    # The four-line winding count applies only to the original six waves.
    if c:
        return [len(k),c,trace,longitudinal,zero,det],rows
    for t in (-.1,-.01,-.001,0.,.001,.01,.1):
        ph = np.exp(-1j*w*t)
        energy = np.sum(abs(w[:,None,None]*ph[:,None,None]*H)**2)
        for N in (128,512,16384):
            z = 2*pi*np.arange(N)/N
            result = []
            for x,y in [(0,0),(0,pi),(pi,0),(pi,pi)]:
                phase = x*k[:,0]+y*k[:,1]+np.outer(z,k[:,2])
                F,G = (np.exp(1j*phase)@(D*ph[:,None])).T
                center = (3+1j)*np.exp(-3j*t)-((1+1j)*np.cos(x)+np.cos(y))*np.exp(-1j*np.sqrt(10)*t)
                exact = np.exp(3j*z)*(center-np.exp(1j*(z-4*t)))
                if max(max(abs(F)),max(abs(G-exact)))>1e-12:
                    raise ValueError('channels')
                gap = abs(abs(center)-1)
                wind = None
                if gap>1e-12:
                    # Strip the known carrier before sampling rapid phase near a zero.
                    envelope = G*np.exp(-3j*z)
                    wind = 3+np.angle(np.roll(envelope,-1)*envelope.conj()).sum()/(2*pi)
                    if N==16384:
                        direct = np.angle(np.roll(G,-1)*G.conj()).sum()/(2*pi)
                        if abs(direct-wind)>1e-10:
                            raise ValueError((t,direct,wind))
                    if abs(wind-3-int(abs(center)<1))>1e-10:
                        raise ValueError((N,t,x,y,wind))
                    wind = round(wind)
                result.append(wind)
            degree = '' if None in result else result[0]-result[1]-result[2]+result[3]
            rows.append([t,N,energy,*result,degree])
    if np.ptp([row[2] for row in rows])>1e-12:
        raise ValueError('energy')
    return [len(k),c,trace,longitudinal,zero,det],rows


if __name__=='__main__':
    out = Path(sys.argv[1])
    base,rows = run(0)
    tuned,_ = run(-11/19)
    with (out/'events_check.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('waves c trace longitudinal tidal_at_origin determinant'.split())
        writer.writerows([base,tuned])
    with (out/'event.csv').open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('time Nz energy winding00 winding0pi windingpi0 windingpipi degree'.split())
        writer.writerows(rows)
