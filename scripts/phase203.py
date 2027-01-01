"""Retarded fluctuation correction at imposed small angular velocity."""
from pathlib import Path
import sys
import numpy as np
from phase201 import Box, profile, base, direct, pair, rotation, kernel

cuts = np.array([1.,2.,4.])
times = 2.**np.arange(-2,7)
root = Path(__file__).resolve().parents[1]/'data'


def trim(modes):
    w,*v = modes
    keep = w<24
    return w[keep],*[a[:,keep] for a in v]


def channels(o,j,k,polar,axial,probes):
    # D multiplies y dot(z) in the rotating Cartesian tangent frame.
    w,a,b = polar
    nu,z = axial
    x,S,C,h,rho = o.x,o.S,o.C,o.h,o.rho
    alpha,beta = rotation(j,k)
    L = np.sqrt(j*(j+1))
    G,Gx = kernel(x,k)
    u = o.p[:,None]*a
    v = (rho/S)[:,None]*b
    du = (np.pad(u,((1,1),(0,0)))[2:]-np.pad(u,((1,1),(0,0)))[:-2])/(2*h)
    shift = alpha*C[:,None]*a+beta*b
    source = (alpha*(du-L*v)-(rho/S)[:,None]*shift)/S[:,None]
    potential = -h*(Gx.T@u+L*(G@v))
    D = x[:,None]**2*shift+o.A[:,None]*source+alpha*(rho/S)[:,None]*potential
    D = h*D.T@z
    P = [h*(g[:,None]*source).T@z for g,_ in probes]
    T,Q = pair(o,j,k,polar,axial,probes)
    # T = D-E. Matrix element of D y p_z + E z p_y.
    r = w[:,None]
    s = nu[None,:]
    gap = r+s
    def vertex(d,t):
        return (s*d+r*(d-t))/np.sqrt(2*r*s*gap)
    spin = vertex(D,T)
    magnetic = [vertex(d,t) for d,t in zip(P,Q)]
    skew = vertex(T/2,T)
    # Verify instantaneous + spectral = static before the modal sum.
    np.testing.assert_allclose(spin**2-D**2/(2*r)-(D-T)**2/(2*s),
                               -T**2/(2*gap),atol=1e-10)
    for d,t,m in zip(P,Q,magnetic):
        np.testing.assert_allclose(spin*m-D*d/(2*r)-(D-T)*(d-t)/(2*s),
                                   -T*t/(2*gap),atol=1e-10)
    static = np.array([T*v/(2*gap) for v in [T,*Q]])
    weights = np.array([spin**2,*(spin*m for m in magnetic),skew**2])
    return gap,static,weights


def solve(sol,R,h):
    o = Box(sol,R,h)
    x = o.x
    probes = [(x*x,2*x),(x*x*np.exp(-x*x/4),2*x*(1-x*x/4)*np.exp(-x*x/4))]
    axes = {k:trim(o.axial(k)) for k in (1,3)}
    dc = np.zeros((len(cuts),3))
    configs = [('instant',0.),*[(label,t) for label in ['box','exp'] for t in times],
               ('scale',R/4)]
    points = [(f,eta) for eta in (.1,.25) for f in (.1,.5,1.,1.3944381,2.,4.)]
    loss = np.zeros((len(cuts),len(configs)+len(points),4),complex)
    minimum = np.inf
    def add(j,modes,axial):
        w = modes[0]
        di,dm = direct(o,j,modes,axial,probes)
        dc[:] += np.exp(-2*(w/cuts[:,None])**2)/(2*w)@np.column_stack([di,*dm])
    for k,axis in axes.items():
        add(k,axis,True)
    for j in (0,2,4):
        pol = trim(o.polar(j,j==4))
        add(j,pol,False)
        for k,axis in axes.items():
            if abs(j-k)!=1: continue
            gap,static,weights = channels(o,j,k,pol,axis,probes)
            minimum = min(minimum,gap.min())
            rho = pol[0][:,None]**2+axis[0][None,:]**2
            reg = np.exp(-rho.ravel()[None,:]/cuts[:,None]**2)
            dc -= reg@static.reshape(3,-1).T
            g = gap.ravel()
            # Each kernel is 1 minus the normalized delayed response.
            L = np.array([np.ones_like(g) if label=='instant' else
                          1/(1+(g*t)**2) if label=='exp' else np.sinc(g*t/np.pi)
                          for label,t in configs])
            C = np.array([-z*z/(g*g-z*z) for z in [complex(*p) for p in points]])
            for col,v in enumerate(weights):
                weighted = reg*v.ravel()
                loss[:,:len(configs),col] += weighted@L.T
                loss[:,len(configs):,col] += weighted@C.T
    old = np.genfromtxt(root/'phase202/filters.csv',names=True,delimiter=',')
    rows,spectra = [],[]
    for i,c in enumerate(cuts):
        ref = old[(old['R']==R)&(old['h']==h)&(old['upper']==c)&(old['lower']==0)]
        if len(ref):
            np.testing.assert_allclose(dc[i],[ref[0]['hard'],ref[0]['rate'],ref[2]['rate']],
                                       rtol=1e-6,atol=1e-8)
        values = np.r_[dc[i],dc[i,0]]
        rows.append([R,h,c,minimum,'static',0.,*values])
        for (label,t),diff in zip(configs,loss[i]):
            rows.append([R,h,c,minimum,label,t,*(values-diff.real)])
        for (f,eta),diff in zip(points,loss[i,len(configs):]):
            resp = values-diff
            assert resp[0].imag>=-1e-11
            spectra.append([R,h,c,f,eta,*resp[:3].real,*resp[:3].imag])
    return rows,spectra


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    sol = profile()
    rows,spectra = [],[]
    for R,h in [(16,.1),(32,.1),(64,.1),(128,.1),(32,.05),(64,.05)]:
        a,b = solve(sol,R,h)
        rows.extend(a)
        spectra.extend(b)
        print(R,h,[(r[4],r[5],round(r[6],6)) for r in a if r[2]==2 and r[5] in [0,1,16]],flush=True)
    base.save(out,'time','R h upper gap window duration inertia uniform local skew',rows)
    base.save(out,'complex','R h upper frequency resolution realI realUniform realLocal imagI imagUniform imagLocal',spectra)


if __name__=='__main__':
    run(Path(sys.argv[1]))
