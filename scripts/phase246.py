"""Connected modular phase for two sustained, linear Gaussian probes."""
import csv
from scipy.linalg import block_diag, expm
from scipy.special import roots_legendre
from phase245_wave import probes, np
from phase246_records import OUT


def response(G,t):
    # J=int S(u) du, H=int (t-u) S(u) du, S(u)=exp(uG).
    I=np.eye(len(G))
    J=np.linalg.solve(G,expm(G*t)-I)
    H=np.linalg.solve(G,J-t*I)
    return J,H[:4,4:],np.linalg.inv(-G[4:,:4])*t


def phase(M,f):
    both=f@M@f
    solo=(f*f)@np.diag(M)
    return (both-solo)/2


def ordinary(radius,d,force):
    # Normalize the same compact spatial bump in L2. Average relative
    # separation of two points drawn with weights proportional to the bump.
    x,w=roots_legendre(120)
    r=radius*(1+x)/2
    dv=4*np.pi*r*r*w*radius/2
    u=(1-(r/radius)**2)**5
    u/=np.sqrt(dv@(u*u))
    weight=dv*u
    strength=force*weight.sum()
    weight/=weight.sum()
    R=r[:,None]
    length=((R+r)**3-abs(R-r)**3)/(6*R*r)
    mean=weight@length@weight
    steady=strength**2/(4*np.pi)
    # Exact angular average of max(d-distance,0)/distance for d>2 radius.
    return steady*mean/(4*d),steady


def run():
    OUT.mkdir(exist_ok=True,parents=True)
    rows=[]
    for radius in (.5,.75):
        for d in (2,4,8,16,32,64):
            for cut,step in ((96,.0025),(128,.00125)):
                X,Y,G,local,h,conversions=probes(radius,d,cut,step)
                cov=block_diag(X,Y)
                F=-local[2,0]*np.sqrt(X[0,0])
                product=block_diag(local,local)
                perm=[0,1,4,5,2,3,6,7]
                product=product[np.ix_(perm,perm)]
                for label,b in zip(('even','odd'),conversions):
                    t=b*d
                    J,H,M=response(G,t)
                    _,zero,zero_static=response(product,t)
                    assert zero[0,2]==zero_static[0,2]==0
                    if d in (2,16) and cut==128:
                        x,w=roots_legendre(160)
                        q=sum(v*(1-u)*expm((1+u)*G*t/2)[0,6] for u,v in zip(x,w))
                        np.testing.assert_allclose(q*t*t/4,H[0,2],atol=2e-10)
                    start,steady=ordinary(radius,d,b*F)
                    for sign in (-1,1):
                        f=np.array([F,0,sign*F,0])
                        v=f@J[:4]
                        contrast=np.exp(-.5*v@cov@v)
                        on,hold=phase(H,f),phase(M,f)
                        assert abs(on-sign*F**2*H[0,2])<1e-10
                        assert abs(phase(M,2*f)-4*hold)<1e-10
                        rows.append([radius,d,cut,step,label,b,sign,F,on,hold,d*hold,
                                     contrast,sign*start,sign*steady])
                        if cut==128 and sign==1 and label=='even':
                            print(radius,d,*np.round([on,hold,d*hold,contrast,start,steady],8))
    with (OUT/'phase.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(('radius d cutoff dk clock rate sign modular_force switched held '
                         'd_held switched_visibility scalar_switched scalar_held').split())
        writer.writerows(rows)


if __name__=='__main__':
    run()
