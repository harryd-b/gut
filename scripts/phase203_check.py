"""Validate driven pairs by evolving the vacuum covariance and compare boxes."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from phase201 import base


def validate():
    rows = []
    for w,v,D,E in [(.7,1.2,.8,-.3),(.1,.2,.5,.6),(1.,1.,1.,-1.)]:
        # Canonical vector y,z,p_y,p_z. H1 is minus the angular generator.
        z = np.zeros((2,2))
        S = np.block([[z,np.eye(2)],[-np.eye(2),z]])
        A = S@np.diag([w*w,v*v,1.,1.])
        G = np.zeros((4,4))
        G[0,3]=G[3,0]=D
        G[1,2]=G[2,1]=E
        V = .5*np.diag([1/w,1/v,w,v])
        drive = -S@G@V
        def rhs(t,y):
            b = A@y[:16].reshape(4,4)+drive
            return np.r_[(b+b.T).ravel(),.5*G.ravel()@y[:16]]
        t = np.array([.25,1.,4.,16.,64.])
        sol = solve_ivp(rhs,(0,t[-1]),np.zeros(17),t_eval=t,method='DOP853',
                        rtol=1e-11,atol=1e-13)
        assert sol.success
        spectral = (v*D+w*E)**2/(2*w*v*(w+v))
        expected = spectral*(1-np.sinc((w+v)*t/np.pi))
        actual = sol.y[-1]/t
        np.testing.assert_allclose(actual,expected,atol=1e-10)
        if w==v:
            assert spectral==0 and max(abs(actual))<1e-12
        for T,p,q in zip(t,expected,actual):
            rows.append([w,v,D,E,T,p,q])
    return rows


def run(out):
    base.save(out,'covariance','w nu D E time prediction integrated',validate())
    data = np.genfromtxt(out/'time.csv',names=True,dtype=None,delimiter=',',encoding='utf8')
    rows,clocks = [],[]
    for c in [1,2,4]:
        group = data[data['upper']==c]
        def subset(R,h):
            return group[(group['R']==R)&(group['h']==h)]
        a,b,d = subset(64,.1),subset(128,.1),subset(64,.05)
        baseline = b[0]['inertia']-a[0]['inertia']
        for x,y,z in zip(a,b,d):
            assert x['window']==y['window']==z['window']
            delta = y['inertia']-x['inertia']
            mesh = abs(x['inertia']/z['inertia']-1)
            radius = abs(x['inertia']/y['inertia']-1)
            rows.append([c,y['window'],y['duration'],x['inertia'],y['inertia'],delta,
                        delta/baseline,mesh,radius,int(max(mesh,radius)<.01),
                        y['skew']-x['skew'],y['uniform']-x['uniform'],y['local']-x['local']])
        for r in [16,32,64,128]:
            block = subset(r,.1)
            final,start = block['inertia'][:2]
            exp = block[block['window']=='exp']
            frac = (exp['inertia']-start)/(final-start)
            assert np.all(np.diff(frac)>0)
            def crossing(y):
                if y<frac[0] or y>frac[-1]:
                    return np.nan
                return np.exp(np.interp(y,frac,np.log(exp['duration'])))
            gap = block['gap'][0]
            clocks.append([c,r,gap,gap*r,crossing(.5),crossing(.9)])
    base.save(out,'stability','upper window T128 I64 I128 delta retained mesh radius passed skew_delta uniform_delta local_delta',rows)
    base.save(out,'clocks','upper R gap Rgap half_time ninety_time',clocks)


if __name__=='__main__':
    run(Path(sys.argv[1]))
