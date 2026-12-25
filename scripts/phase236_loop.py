"""Contractible pair excursion. No minimal charge of tangent waves."""
from pathlib import Path
import numpy as np
from scipy.special import j1
from phase161 import save
from phase207 import core,eye,rule,core_measure
from phase207_tail import mul
from phase216 import integrate

OUT=Path(__file__).resolve().parents[1]/'data'/'phase236'


def phase(n,R,reverse):
    # Radial path out and back cancels as a line integral, even in overlap.
    # On the circle the supports are disjoint. Only the moving factor
    # contributes J^y. Evaluate that component as a signed determinant.
    r,w=rule(n)
    h=.025/n
    p=np.outer(r,[.36,.48,.8])
    X=core(p,eye)
    dx,dy,dz=[(core(p+h*e,eye)-core(p-h*e,eye))/(2*h) for e in eye]
    u,v=rule(48)
    angle=2*np.pi*u
    orient=-1 if reverse else 1
    # -partial_angle U = d'(angle) . grad U at fixed lab coordinate.
    vx=-R*np.sin(angle)
    vy=orient*R*np.cos(angle)
    column=vx[:,None,None]*dx+vy[:,None,None]*dy
    W=np.broadcast_to(X,column.shape)
    mat=np.stack([W,np.broadcast_to(dx,W.shape),column,np.broadcast_to(dz,W.shape)],axis=-1)
    Jy=-np.linalg.det(mat)*(2/np.pi)*r**2*w
    # Angular average of sin(k x)/k on a sphere: sinc(k r)*sin(k center)/k.
    # Obtain the reference radial transform from a finer independent grid.
    rr,_=rule(2*n)
    _,shell=core_measure(eye,2*n)
    for k in (0.,.2,1.,2.,4.):
        x=R*np.cos(angle)
        Bprobe=x*np.sinc(k*x/np.pi)
        actual=2*np.pi*(v*Bprobe)@(Jy@np.sinc(k*r/np.pi))
        form=shell@np.sinc(k*rr/np.pi)
        ideal=orient*np.pi*R**2*(1 if not k else 2*j1(k*R)/(k*R))*form
        error=abs(actual-ideal)/(np.pi*R**2)
        yield [n,R,orient,k,actual,ideal,error]


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[row for n in (64,128,256) for R in (2.,3.) for rev in (False,True)
          for row in phase(n,R,rev)]
    assert max(r[-1] for r in rows if r[0]==256)<2e-6
    for R in (2.,3.):
        for k in (0.,.2,1.,2.,4.):
            a,b=[r[4] for r in rows if r[:2]==[256,R] and r[3]==k]
            assert abs(a+b)<1e-10
            if k==0:
                assert abs(a/(np.pi*R**2)-1)<2e-6
    save(OUT,'flux','order radius orientation k current_integral form_factor_check area_error',rows)
    checks=[]
    # Phase 216 section formula on the radial legs along x. The supports
    # lie entirely in the transverse disk on the sampled x=1 section.
    for d in (.5,1.,1.5,2.):
        outward=integrate(32,1,0,d,True)
        inward=integrate(32,1,d,0,True)
        assert abs(outward+inward)<1e-10
        checks.append([d,outward,inward,outward+inward])
    assert abs(checks[-1][1]-1)<1e-4
    pts=np.random.default_rng(236).normal(size=(500,3))*.3
    field=core(pts,eye)
    end=mul(field,field*[1,-1,-1,-1])
    np.testing.assert_allclose(end,np.broadcast_to([1,0,0,0],end.shape),atol=1e-13)
    save(OUT,'legs','distance outward inward net',checks)
    print(rows[-20],checks[-1])


if __name__=='__main__':
    run()

