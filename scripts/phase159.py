"""Coherent tensor polarization, normalized lift and constrained wave controls."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.fft import fftn, fftfreq

pi = np.pi
times = [0,.25,.5,.75,1.]


def require(test, data):
    if not test:
        raise ValueError(data)


def save(out,name,columns,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(columns.split())
        writer.writerows(rows)


def orientation(out):
    plus = np.diag([1.,-1.,0.])/np.sqrt(2)
    cross = np.array([[0,1.,0],[1.,0,0],[0,0,0]])/np.sqrt(2)
    E = (plus+1j*cross)/np.sqrt(2)
    u,v = .6,.8j
    wave = u*E+v*E.conj()
    values = []
    for angle in np.linspace(0,2*pi,257):
        c,s = np.cos(angle),np.sin(angle)
        R = np.array([[c,-s,0],[s,c,0],[0,0,1.]])
        rotated = R@wave@R.T
        a,b = np.vdot(E,rotated),np.vdot(E.conj(),rotated)
        chi = 2*a.conjugate()*b
        test = abs(chi-2*u*v*np.exp(4j*angle))
        probe = R@plus@R.T
        require(max(test,abs(np.vdot(probe,rotated)-np.vdot(plus,wave)))<1e-12,test)
        values.append(chi)
    winding = np.unwrap(np.angle(values))
    turns = (winding[-1]-winding[0])/(2*pi)
    require(abs(turns-4)<1e-12,turns)
    print('Stokes turns',turns)
    rows = []
    for H in (-2,-1,1,2):
        for weight in (0,1,2,4):
            for count in (1,2):
                parity = H*(H-weight)*count%2
                rows.append([H,weight,count,parity,(-1)**parity])
    save(out,'loops','H target_weight turns class odd_sign',rows)


def topology(out):
    rows = []
    for t in (0,.25,.49,.499,.5,.501,.51,.75,1):
        a,b = 2*t-1,2*(1-t)
        degree = err = ''
        if a!=0:
            def density(r):
                d = (r*r+a)**2+(b*r)**2
                return 2/pi*(b*r)**2*b*(r*r-a)/d**2
            q1,e1 = quad(density,0,1,epsabs=1e-12,epsrel=1e-12,limit=500)
            q2,e2 = quad(density,1,np.inf,epsabs=1e-12,epsrel=1e-12)
            degree,err = q1+q2,e1+e2
            require(abs(degree-int(t<.5))<1e-9,(degree,t))
        rows.append([t,abs(a),degree,err])
    save(out,'unwind','t center_amplitude H quadrature_error',rows)


def projection(k0,N,t):
    x = np.arange(-N//2,N//2)*16/N
    X,Y,Z = np.meshgrid(x,x,x,indexing='ij',sparse=True)
    r2 = X**2+Y**2+Z**2
    common = np.exp(-r2/2+1j*k0*Z)/(1+r2)
    def fourier(z):
        return fftn(z,workers=1,norm='ortho',overwrite_x=True)
    U = fourier(common*(r2+2*t-1-2j*(1-t)*Z))
    V = fourier(common*(2*(1-t)*(X+1j*Y)))
    del common,r2
    k = 2*pi*fftfreq(N,16/N)
    ky,kz = np.meshgrid(k,k,indexing='ij')
    raw = kept = energy = action = 0.
    trace = divergence = 0.
    for i,kx in enumerate(k):
        p = np.sqrt(kx*kx+ky**2+kz**2)
        p0 = np.where(p==0,1,p)
        d = np.stack([kx/p0,ky/p0,kz/p0],axis=-1)
        P = np.eye(3)-d[...,None]*d[...,None,:]
        P[p==0] = 0
        T = np.zeros_like(P,dtype=complex)
        T[:,:,0,0] = (U[i]+V[i])/2
        T[:,:,1,1] = -T[:,:,0,0]
        T[:,:,0,1] = T[:,:,1,0] = 1j*(U[i]-V[i])/2
        A = P@T@P
        A -= .5*P*np.trace(A,axis1=-2,axis2=-1)[...,None,None]
        power = np.sum(abs(A)**2,axis=(-1,-2))
        raw += np.sum(abs(T)**2)
        kept += power.sum()
        energy += (p*p*power).sum()
        action += (p*power).sum()
        trace += np.sum(abs(np.trace(A,axis1=-2,axis2=-1))**2)
        divergence += np.sum(abs(A@d[...,None])**2)
    vol = (16/N)**3
    return [N,k0/pi,t,1-kept/raw,kept*vol,energy*vol,action*vol,
            np.sqrt(trace/kept),np.sqrt(divergence/kept)]


def main(out):
    out.mkdir(exist_ok=True,parents=True)
    orientation(out)
    topology(out)
    rows = []
    for k0 in (pi,2*pi):
        for t in times:
            pair = [projection(k0,N,t) for N in (64,96)]
            rows.extend(pair)
            print(k0/pi,t,pair[0][3],pair[1][3],pair[1][5])
    save(out,'wave','N k_over_pi t loss norm2 energy action trace divergence',rows)
    for coarse,fine in zip(rows[::2],rows[1::2]):
        require(abs(fine[3]-coarse[3])<.005 and max(fine[-2:])<1e-10 and
                0<fine[5]<np.inf,(coarse,fine))
    # Energy along a linear interpolation is quadratic, including between samples.
    minima = []
    for k in (1,2):
        sample = np.array([r for r in rows if r[0]==96 and r[1]==k])
        for col,name in [(4,'norm2'),(5,'energy'),(6,'action')]:
            poly = np.polyfit(sample[:,2],sample[:,col],2)
            arg = np.clip(-poly[1]/(2*poly[0]),0,1)
            minimum = np.polyval(poly,arg)
            error = max(abs(np.polyval(poly,sample[:,2])-sample[:,col]))
            require(poly[0]>0 and minimum>0 and error<1e-9,(k,name,minimum,error))
            minima.append([k,name,arg,minimum,error])
    save(out,'minima','k_over_pi quantity t_min minimum fit_residual',minima)


if __name__=='__main__':
    main(Path(sys.argv[1]))
