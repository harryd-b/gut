"""Undriven small-spin limit and conservative two-coordinate check."""
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from phase198 import coefficients, local, model


def predict(data):
    s,K,L,m,b,P,B,C = data
    I,D,f,F = local(data)
    w = np.sqrt(C/B)
    modes,V = eigh(s*P,D)
    assert min(modes)>0
    # a = J * radial amplitude * response * sin(w t) to first order in J.
    response = -w*np.linalg.solve(s*P-w*w*D,f)
    check = -w*V@((V.T@f)/(modes-w*w))
    np.testing.assert_allclose(response,check,rtol=1e-6,atol=1e-7)
    extra = -.5*w*(F@response)
    return [w,np.sqrt(modes[np.argmin(abs(modes-w*w))]),min(abs(modes/w**2-1)),
            m[0]*s*s/I,extra,np.sqrt(response@D@response)]


def evolve(data,J,prepared):
    # Solve the gyroscopic linear system retaining the reciprocal force.
    # Terms of order J^2 in the equilibrium position and stiffness are omitted.
    s,K,L,m,b,P,B,C = data
    I,D,f,F = local(data)
    d,p,g,c = D.item(),s*P.item(),J*f.item(),F.item()
    roots = np.roots([B*d,-(C*d+B*p+g*g),C*p])
    w = np.sqrt(roots[np.argmin(abs(roots-C/B))])
    amplitude = -g*w/(p-d*w*w) if prepared else 0.
    def rhs(t,y):
        r,a,v,u = y
        return [v,u,(-C*r-g*u)/B,(-p*a+g*v)/d]
    periods = 100
    t = np.linspace(0,2*np.pi*periods/w,periods*256+1)
    sol = solve_ivp(rhs,(0,t[-1]),[1.,0.,0.,w*amplitude],t_eval=t,
                    method='DOP853',rtol=1e-11,atol=1e-13)
    assert sol.success
    r,a,v,u = sol.y
    energy = C*r*r+p*a*a+B*v*v+d*u*u
    drift = max(abs(energy/energy[0]-1))
    assert drift<1e-7
    # Closed area term only. Endpoint terms for open segments are excluded.
    area = c*a*v
    mean = lambda count: np.trapezoid(area[:count*256+1],t[:count*256+1])/t[count*256]
    if prepared:
        assert abs(mean(100)+.5*c*w*amplitude)<1e-9
    if not J:
        assert max(abs(a))==0
    return [J,int(prepared),w,max(abs(a)),mean(1),mean(10),mean(100),drift]


def run(out):
    rows = []
    for signed in (False,True):
        for name,widths in [('narrow',[.5]),('primary',[1.]),('wide',[2.]),
                            ('three',[.5,1.,2.]),('five',[.25,.5,1.,2.,4.]),
                            ('seven',2.**np.arange(-3,4)),('nine',2.**np.arange(-4,5))]:
            for right,n in [(40,6000),(80,12000),(80,24000)]:
                data = coefficients(right,n,signed,widths)
                result = predict(data)
                rows.append([int(signed),name,right,n,*result])
            if name=='primary':
                for r in rows[-3:-1]:
                    np.testing.assert_allclose(r[4:],rows[-1][4:],rtol=.001,atol=1e-7)
            print(signed,name,*[round(x,6) for x in result])
    model.save(out,'modes','signed basis outer cells radial nearest_twist detuning rigid_per_J cycle_per_J_eps2 response_norm',rows)
    data = coefficients(80,24000)
    runs = [evolve(data,J,prep) for J,prep in [(0,False),(.001,False),(-.001,False),
                                                (.001,True),(.0005,True)]]
    assert abs(runs[1][6]+runs[2][6])<1e-10
    for r in runs[3:]:
        np.testing.assert_allclose(r[6]/r[0],predict(data)[4],rtol=.001)
    model.save(out,'evolution','J prepared frequency max_twist_per_eps area1 area10 area100 drift',runs)


if __name__=='__main__':
    run(Path(sys.argv[1]))
