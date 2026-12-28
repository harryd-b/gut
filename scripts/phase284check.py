"""Numerical gates and exploratory radial growth-rate estimate."""
from phase284base import *
from phase284stability import hessian
from scipy.optimize import brentq
modes=read('modes')
resp=read('response')
assert max(modes['error'])<1e-7
print('max spectral error',max(modes['error']))
diffs=[]
for label in cases:
    for probe in ['rotation','taper']:
        a=resp[(resp['branch']==label)&(resp['probe']==probe)&(resp['geometry']=='own')]
        assert len(a)==4
        for key in ['static','staticMassive','half','unit']:
            v=a[key]
            diffs.append(max(abs(v[:-1]/v[1:]-1)))
    r=read('radial')
    z=r[(r['branch']==label)&(r['live']==1)]
    b=read('variations')
    t=b[b['branch']==label]
    sign=-1 if label=='B' else 1
    assert min(sign*z['low'])>1e-4 and min(z['second'])>0
    assert min(sign*t['plus'])>0 and min(sign*t['minus'])>0
    assert abs(z['low'][-1]-t['quadratic'][-1])<1e-4
print('max mesh/box difference',max(diffs))
assert max(diffs)<.01
# Check the signed direction and angular amplitude directly from the
# pullback of the volume form with Phi=phi-Omega*t.
for theta,om in [(1.2,.25),(.7,-.4)]:
    M=np.array([[0.,-.8,0.,0.],[0.,0.,1.,0.],[-om,0.,0.,1.]])
    vec=np.array([(-1)**i*np.linalg.det(np.delete(M,i,axis=1)) for i in range(4)])*np.sin(theta)
    assert abs(vec[-1]/vec[0]-om)<1e-12
u,w=np.polynomial.legendre.leggauss(12)
assert abs(w@(1-u*u)/2-2/3)<1e-12
pts=[]
for R,n in [(20,600),(20,1200),(40,1200),(40,2400),(60,3600)]:
    f=lambda g:hessian('B',R,n,True,rate=g)
    g=brentq(f,0,2,xtol=1e-9)
    assert abs(f(g))<1e-6
    pts.append(dict(R=R,n=n,rate=g,efold=1/g,centerTime=read('branches')['center'][1]/g))
    print(pts[-1])
save('growth',pts)
