"""Independent fixed-spin algebra, free rotation and tangent curvature checks."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson
from phase168 import profile, base


def algebra():
    rng = np.random.default_rng(200)
    for I,J,mix in rng.uniform(.1,2,(30,3)):
        v = (J-mix)/I
        assert abs(.5*I*v*v+mix*v-J*v + (J-mix)**2/(2*I))<1e-13
    # Two degenerate Cartesian oscillators. Rotation shifts frequencies oppositely.
    for w in [.2,1.,5.]:
        for a in [-.05,0,.05]:
            E = np.eye(2)
            rot = np.array([[0,-a],[a,0]])
            flow = np.block([[rot,E],[-w*w*E,rot]])
            pos = np.sort(np.linalg.eigvals(flow).imag)[2:]
            np.testing.assert_allclose(pos,[w-abs(a),w+abs(a)],atol=1e-12)


def tangent():
    sol = profile()
    x = np.linspace(.0001,10,20001)
    F,V = sol.sol(np.log(x))
    S,C = np.sin(F),np.cos(F)
    Fp = V/x
    # Cartesian sphere exponential, evaluated in the (U0,U3,azimuth) volume chart.
    z,weight = np.polynomial.legendre.leggauss(10)
    rows = []
    for name in ['radial','twist']:
        u = x*np.exp(-x*x)
        p,t = (u,0*u) if name=='radial' else (0*u,u)
        def direct(e):
            inertia,moment = 0.,0.
            for mu,w in zip(z,weight):
                def chart(y):
                    norm = np.sqrt(p*p+(1-y*y)*t*t)
                    a,b = np.cos(e*norm),e*np.sinc(e*norm/np.pi)
                    return a*C-b*p*S,y*(a*S+b*p*C)
                v,l = chart(mu)
                dv,dl = chart(mu+1e-12j)
                jac = (np.gradient(v,x,edge_order=2)*dl.imag-
                       np.gradient(l,x,edge_order=2)*dv.imag)/1e-12
                inertia += .75*w*simpson(x*x*(1-v*v-l*l),x=x)
                moment += 1.5*w*(1-mu*mu)/np.pi*simpson(x*x*jac,x=x)
            return np.array([inertia,moment])
        eps = .002
        measured = (direct(eps)+direct(-eps)-2*direct(0))/(2*eps**2)
        expectI = simpson(x*x*(np.cos(2*F)*p*p+(1-.8*S*S)*t*t),x=x)
        expectM = simpson((2*x*S*C*(2*p*p+.8*t*t)+.4*x*x*Fp*t*t)/np.pi,x=x)
        np.testing.assert_allclose(measured,[expectI,expectM],rtol=3e-5,atol=1e-8)
        rows.append([name,expectI,measured[0],expectM,measured[1]])
    return rows


def run(out):
    algebra()
    base.save(out,'tangent','case sigma numeric_sigma dipole numeric_dipole',tangent())
    table = np.genfromtxt(out/'matched.csv',names=True,delimiter=',')
    def get(R,h,c):
        a = table[(table['R']==R)&(table['h']==h)&(table['cutoff']==c)]
        assert len(a)==1
        return a[0]['correction']
    rows = []
    for c in np.unique(table['cutoff']):
        fine = get(64,.025,c)
        mesh = abs(get(64,.05,c)/fine-1)
        box = abs(get(32,.025,c)/fine-1)
        rows.append([c,fine,mesh,box,int(max(mesh,box)<.01)])
    base.save(out,'stability','cutoff correction mesh_change box_change both_pass',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
