"""Conditional radial lifts of interval data. No fitted charge or mass."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import simpson, cumulative_simpson
from phase206 import profile,save


def shell(y,p,epsilon):
    # One choice of angle mapping, with endpoint-preserving deformation.
    z = p[-1]-p
    F = np.pi*z+.5*epsilon*np.sin(2*np.pi*z)
    V = np.gradient(F,y,edge_order=2)
    dq = -2*np.sin(F)**2*V/np.pi
    q = cumulative_simpson(dq,x=y,initial=0)
    endpoint = p[-1]-p[0]
    exact = endpoint-(F-.5*np.sin(2*F))/np.pi
    assert abs(q[-1]-endpoint)<1.e-4
    assert max(abs(q-exact))<1.e-4
    x = np.exp(y)
    I2 = simpson(x*(V*V+2*np.sin(F)**2),x=y)
    IC = simpson(q*q/x,x=y)+q[-1]**2/x[-1]
    s = np.sqrt(IC/I2)
    # Independently evaluate the static field equation on the optimized shape.
    lhs = np.gradient(V,y,edge_order=2)+V
    rhs = np.sin(2*F)-2*q*np.sin(F)**2/(np.pi*(s*x)**2)
    err = np.linalg.norm(lhs-rhs)/(np.linalg.norm(lhs)+np.linalg.norm(rhs))
    mismatch = max(abs(q-(p-p[0])))
    return [endpoint,q[-1],s,np.sqrt(I2*IC),mismatch,err],q


def angular(n):
    theta = np.linspace(0,np.pi,n)
    phi = np.linspace(0,2*np.pi,n)
    u,v = np.meshgrid(theta,phi,indexing='ij')
    N = np.stack([np.sin(u)*np.cos(v),np.sin(u)*np.sin(v),np.cos(u)],axis=-1)
    normal = np.stack([np.cos(2*u),-np.sin(2*u),np.zeros_like(u)],axis=-1)
    def degree(a):
        jac = np.cross(np.gradient(a,theta,axis=0,edge_order=2),
                       np.gradient(a,phi,axis=1,edge_order=2))
        return simpson(simpson((jac*a).sum(axis=-1),x=phi),x=theta)/(4*np.pi)
    rows = []
    for name,a,want in [('identity',N,1),('proper',N[:,:,[1,2,0]],1),
                        ('reflected',-N,-1),('wall_normal',normal,0)]:
        value = degree(a)
        assert abs(value-want)<.001
        rows.append([n,name,value])
    return rows


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    rows,samples = [],[]
    for n in [4001,8001]:
        y = np.linspace(-4,4,n)
        for name in ['plus','minus','mirror','shift','shape','neutral','double']:
            p = profile(y,name)
            for e in [0.,.5,-.5]:
                values,q = shell(y,p,e)
                rows.append([n,name,e,*values])
                if n==8001 and name=='plus':
                    samples.extend([e,t,j,k] for t,j,k in zip(y[::10],p[::10],q[::10]))
    np.testing.assert_allclose([r[3:] for r in rows[:21]],[r[3:] for r in rows[21:]],
                               rtol=.001,atol=1e-4)
    save(out,'lift','cells profile deformation jump flux scale energy local_error eom_error',rows)
    save(out,'shells','deformation y profile flux',samples)
    save(out,'angular','samples map degree',angular(201)+angular(401))


if __name__=='__main__':
    run(Path(sys.argv[1]))
