"""Unequal hedgehog profiles. Axis locking, unit common coupling."""
from pathlib import Path
from math import comb
import numpy as np
from scipy.integrate import solve_bvp,simpson,cumulative_simpson
from scipy.optimize import brentq,linear_sum_assignment
from scipy.linalg import eig_banded
from phase161 import charge,qp,save
from phase235_core import A
from phase282gravity import solve

pi = np.pi
tau = 1/8
out = Path(__file__).resolve().parents[1]/'data'/'phase330'
out.mkdir(parents=True,exist_ok=True)
groups = {'one':([0],False),'quarter':([0,3,4],False),'third':([0,5,6,11],False),
          'half':([0,1,2,3,6,9],False),'two_thirds':([0,1,3,5,6,8,10,11],False),
          'whole':(list(range(12)),False),'neutral':([0,1,2,3,6,9],True),
          'mixed':([0,1,3,5,6,8,10,11],True)}


def group(label):
    nodes,both = groups[label]
    mask = np.isin(np.arange(12),nodes)
    degree = A@mask
    p = mask.mean()
    assert np.ptp(degree[mask])==0
    if both:
        assert np.ptp(degree[~mask])==0
    return mask,p,both,int(6-degree[mask][0])


def terms(y,z,label):
    mask,p,both,c = group(label)
    F,u,H,v,V,h,C,a = z
    r = np.exp(y)
    N,B = 1-C,np.exp(a)
    q,t = charge(F),-charge(H) if both else np.zeros_like(F)
    X,Y = q+(1-p)*h,t-p*h
    d = np.cos(F)-np.cos(H)
    U = (2*(p*np.sin(F)**2+(1-p)*np.sin(H)**2)
         +(p*X**2+(1-p)*Y**2)/r**2+tau*p*c*r*r*d*d)
    P = p*(1-p)*(r*V/B)**2/N
    S = np.sin(2*F)+qp(F)*X/r**2-tau*c*r*r*d*np.sin(F)
    T = np.sin(2*H)-qp(H)*Y/r**2
    if both:
        T += tau*c*p/(1-p)*r*r*d*np.sin(H)
    return r,N,B,X,Y,U,P,S,T


def branch(label,lo,hi,tol):
    mask,p,both,c = group(label)
    m = p-(1-p)*both
    y = np.linspace(np.log(lo),np.log(hi),601)
    seed = solve(m*m if both else p,lo,hi,tol)
    F,u,V,h = seed.sol(y)
    zero = np.zeros_like(F)
    z = np.array([F,u,F*both,u*both,V*(1+both),h*(1+both),zero,zero])
    for k in (0.,.05,.10):
        def ode(y,z):
            F,u,H,v,V,h,C,a = z
            r,N,B,X,Y,U,P,S,T = terms(y,z,label)
            drag = 1+(C-k*U)/N
            grad = p*u*u+(1-p)*v*v
            return np.array([u,S/N-drag*u,v,T/N-drag*v,-B*(X-Y)/r,
                             -r**3*V/(B*N),k*(N*grad+U+P)-C,k*(grad+P/N)])
        def bc(l,b):
            core = p*l[1]**2+(1-p)*l[3]**2+p*(1-p)*(lo*l[4]*np.exp(-l[7]))**2/3
            diff = charge(b[0])+(charge(b[2]) if both else 0)
            return [l[0]-l[1]-pi,b[1]+2*b[0],l[2]-l[3]-pi*both if both else l[2],
                    b[3]+2*b[2],l[5]+lo**3*l[4]*np.exp(-l[7])/3,
                    diff+b[5]-hi*(1+hi)*b[4],l[6]-k*core,b[7]]
        sol = solve_bvp(ode,bc,y,z,tol=tol,max_nodes=30000)
        if not sol.success:
            raise RuntimeError((label,k,sol.message))
        z = sol.sol(y)
        yield k,sol


def measure(label,k,sol,lo,hi):
    mask,p,both,c = group(label)
    y = np.linspace(np.log(lo),np.log(hi),12001)
    z = sol.sol(y)
    F,u,H,v,V,h,C,a = z
    r,N,B,X,Y,U,P,S,T = terms(y,z,label)
    m = p-(1-p)*both
    tail = m*m/hi+2*hi*(p*F[-1]**2+(1-p)*H[-1]**2)
    integral = simpson(r*(N*(p*u*u+(1-p)*v*v)+U+P),x=y)+tail
    if k:
        integral += lo*C[0]/k
    error = abs(hi*C[-1]/k+tail-integral) if k else 0.
    assert min(N)>0 and error<1.e-5
    assert abs(p*X[-1]+(1-p)*Y[-1]-m)<1.e-6
    half = lambda i:np.exp(brentq(lambda t:sol.sol(t)[i]-pi/2,y[0],y[-1]))
    # Reconstruct the ungrouped site forces, including unwound sites.
    z0 = z[:,::30]
    angles = np.where(mask[:,None],z0[0],z0[2])
    sign = np.where(mask[:,None],1,-int(both))
    q = sign*charge(angles)
    rel = (mask[:,None]-p)*z0[5]
    x = r[::30]
    force = (np.sin(2*angles)+sign*qp(angles)*(q+rel)/x**2
             -tau*x*x*np.sin(angles)*((6*np.eye(12)-A)@np.cos(angles)))
    err = np.max(abs(force-np.where(mask[:,None],S[::30],T[::30])))
    assert err<1.e-8
    return [label,k,hi,m,integral/(8*pi),half(0),half(2) if both else None,
            np.max(abs(F-H)) if both else None,B[0]*np.sqrt(N[0]),min(N),
            max(sol.rms_residuals),error,err]


def run():
    rows = []
    tests,displaced = [],[]
    for lo,hi,tol in [(1e-4,40,1.e-6),(5.e-5,80,5.e-8)]:
        for label in groups:
            for k,sol in branch(label,lo,hi,tol):
                row = measure(label,k,sol,lo,hi)
                rows.append(row)
                tests.append([label,k,hi,*radial(label,k,sol,480 if hi==40 else 960,hi)])
                if label=='neutral' and k==0 and hi==80:
                    for points,angles in [(3001,96),(6001,192)]:
                        displaced.extend(separation(sol,points,angles))
                if label=='one' and k==0 and hi==80:
                    pair_gain = pairing(sol)
                if hi==80:
                    print(*row[:8],flush=True)
    save(out,'cores','label gravity outer flux mass r_plus r_minus profile_split clock minN residual mass_error force_error',rows)
    save(out,'radial','label gravity outer collective_lower relative_lower',tests)
    save(out,'displacement','points angles distance vector_cost axis_cost',displaced)
    np.testing.assert_allclose(np.array(displaced[:12])[:,3:],np.array(displaced[12:])[:,3:],atol=2.e-7)
    channels(rows[24:],pair_gain,displaced[-1])
    for a,b in zip(rows[:24],rows[24:]):
        np.testing.assert_allclose([a[i] for i in (4,5,8,9)],
                                   [b[i] for i in (4,5,8,9)],rtol=1.e-4)

def radial(label,k,sol,n,hi):
    # Lower comparison: permit screening fluctuations even along the photon,
    # drop the positive scalar difference square, bound the dormant diagonal.
    mask,p,both,c = group(label)
    grid,dy = np.linspace(np.log(.0005),np.log(hi),n+1,retstep=True)
    y = (grid[:-1]+grid[1:])/2
    z = sol.sol(y)
    F,u,H,v,V,h,C,a = z
    r,N,B,X,Y,*_ = terms(y,z,label)
    delta = np.cos(F)-np.cos(H)
    blocks = [(p,F,u,X,1,1-p,c*delta)]
    if p<1:
        blocks.append((1-p,H,v,Y,-int(both),-p,-delta*max((A@mask)[~mask])))
    def low(sub,live):
        b = 2*len(sub)
        size = 2*b
        M = np.zeros((n,size,size))
        l = np.zeros((n,size))
        t = np.zeros_like(l)
        for i,(weight,f,g,field,sign,screen,lc) in enumerate(sub):
            basis = np.eye(size)
            e = (basis[2*i]+basis[b+2*i])/2
            de = (basis[b+2*i]-basis[2*i])/dy
            m = np.roll(e,1)
            dm = np.roll(de,1)+2*m
            cur = sign*qp(f)
            W = (2*np.cos(2*f)+(cur**2-2*sign*np.sin(2*f)*field/pi)/r**2
                 -tau*r*r*np.cos(f)*lc)
            M += N[:,None,None]*(np.outer(de,de)+np.outer(dm,dm))
            M += W[:,None,None]*np.outer(e,e)+r[:,None,None]**2*np.outer(m,m)
            M += cur[:,None,None]*(np.outer(e,m)+np.outer(m,e))
            val = -screen*r*V/(B*N)
            l += np.sqrt(weight)*(g[:,None]*e+val[:,None]*m)
            t += np.sqrt(weight)*(g[:,None]*de+val[:,None]*dm)
        if live:
            M -= (2*k*N)[:,None,None]*(l[:,:,None]*t[:,None,:]+t[:,:,None]*l[:,None,:])
        M *= (r*B*dy)[:,None,None]
        norm = np.repeat(np.sqrt(np.exp(grid+sol.sol(grid)[5])*dy),b)
        band = np.zeros((size,len(norm)))
        for i in range(size):
            for j in range(i+1):
                band[i-j,j:j+b*n:b] += M[:,i,j]/(norm[i:i+b*n:b]*norm[j:j+b*n:b])
        ab = band[:,b:-b].copy()
        for i in range(1,size):
            ab[i,-i:] = 0
        return eig_banded(ab,lower=True,select='i',select_range=(0,0),eigvals_only=True)[0]
    return low(blocks,True),min(low([sub],False) for sub in blocks)


def separation(sol,points,angles):
    y = np.linspace(np.log(5e-5),np.log(80),points)
    r = np.exp(y)
    F,u,V = sol.sol(y)[[0,1,4]]
    dq = qp(F)*u
    coul = 1/80+cumulative_simpson((charge(F)/r)[::-1],x=-y[::-1],initial=0)[::-1]
    # Coulomb potential equals exterior value plus integral from r to infinity.
    K = coul-V/2  # Difference potential for two opposite unit profiles.
    mean0 = simpson(dq*K,x=y)
    h = sol.sol(y)[5]
    q = charge(F)
    check = simpson((q*q-(q+h/2)**2)/r-r**3*(V/2)**2,x=y)+1/80
    np.testing.assert_allclose(mean0,check,atol=1.e-7)
    assert abs(simpson(dq,x=y)-1)<1e-6 and np.min(K)>0
    z,w = np.polynomial.legendre.leggauss(angles)
    rows = []
    for d in (0.,.05,.1,.25,.5,1.,2.,4.,8.,16.,32.,np.inf):
        if np.isfinite(d):
            s = np.sqrt((r[:,None]-d)**2+2*r[:,None]*d*(1-z))
            phi = np.interp(np.log(np.maximum(s,1.e-20)),y,K)
            phi[s>80] = 1/s[s>80]
            mean = simpson(dq*(phi@w/2),x=y)
            G = np.interp(np.log(np.maximum(s,1.e-20)),y,F,left=pi,right=0.)
            sin2 = d*d*(1-z*z)/np.maximum(s*s,1.e-25)
            lock = (2*(1-np.cos(F[:,None]))*(np.cos(G)-np.cos(F[:,None]))+
                    np.sin(F[:,None])**2*np.sin(G)**2*sin2)
            integral = simpson(r**3*(lock@w/2),x=y)
        else:
            mean = 0.
            integral = 2*simpson(r**3*(1-np.cos(F))**2,x=y)
        rows.append([points,angles,d,(mean0-mean)/(16*pi),2*tau*integral/(8*pi)])
    return rows

def pairing(sol):
    matches = []
    for label in ('mixed','neutral'):
        mask = group(label)[0]
        neg,pos = np.where(~mask)[0],np.where(mask)[0]
        I,J = linear_sum_assignment(-A[np.ix_(neg,pos)])
        pairs = list(zip(neg[I],pos[J]))
        assert len(pairs)==len(neg)
        assert len({x for pair in pairs for x in pair})==2*len(pairs)
        assert all(not mask[i] and mask[j] and A[i,j] for i,j in pairs)
        matches.extend([label,i,j] for i,j in pairs)
    save(out,'pairs','parent negative positive',matches)
    y = np.linspace(np.log(5e-5),np.log(80),12001)
    r = np.exp(y)
    F,u,H,v,V,h,C,a = sol.sol(y)
    q = charge(F)
    kernel = simpson((q*q-(q+h)**2)/r-r**3*V**2,x=y)+1/80
    scalar = simpson(r**3*(1-np.cos(F))**2,x=y)
    return kernel/(144*4*pi)+2*tau*scalar/(12*8*pi)


def channels(rows,pair_gain,end):
    table = []
    for k in (0.,.05,.10):
        M = {x[0]:x[4] for x in rows if x[1]==k}
        def compare(parent,channel,m):
            table.append([k,parent,channel,M[parent],m,m-M[parent]])
        for key in groups:
            if key=='one':
                continue
            n = 12 if groups[key][1] else len(groups[key][0])
            compare(key,'singletons',n*M['one'])
        compare('whole','two_halves',2*M['half'])
        compare('neutral','opposite_halves',2*M['half'])
        compare('mixed','opposite_groups',M['third']+M['two_thirds'])
        if k==0:
            assert 0<2*M['half']-M['neutral']<sum(end[3:])
            compare('mixed','four_pairs_plus_four_singles',12*M['one']-4*pair_gain)
            compare('neutral','six_pairs',12*M['one']-6*pair_gain)
    save(out,'channels','gravity parent channel initial endpoint cost',table)
    labels = []
    for total in range(-12,13):
        ways = sum(comb(12,p)*comb(12-p,p-total) for p in range(13) if 0<=p-total<=12-p)
        labels.append([total,total/12,comb(12,(total+12)//2) if total%2==0 else 0,ways])
    assert sum(x[-1] for x in labels)==3**12
    save(out,'charges','degree_sum flux signs_only signs_or_vacuum',labels)

def check_plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    read = lambda name: np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    radial_data = read('radial')
    for key in ('collective_lower','relative_lower'):
        assert min(radial_data[key])>0
        np.testing.assert_allclose(*np.split(radial_data[key],2),rtol=.01)
    old = np.genfromtxt(out.parent/'phase329/cores.csv',names=True,delimiter=',')
    cores = read('cores')
    for label,s in [('whole',1),('neutral',0)]:
        previous = old[(old['outer']==80)&(old['m2']==0)&(old['s']==s)]
        current = cores[(cores['outer']==80)&(cores['label']==label)&(cores['gravity']>0)]
        np.testing.assert_allclose(current['mass'],previous['mass'],rtol=1.e-6)
    fig,(a,b) = plt.subplots(1,2,figsize=(10.5,4.35),layout='constrained')
    d = read('displacement')
    d = d[d['points']==6001]
    E = d['vector_cost']+d['axis_cost']
    a.semilogx(d['distance'][1:-1],E[1:-1],color='#195481',marker='o',ms=4)
    a.axhline(E[-1],ls='--',color='#007768',label='Infinite separation')
    a.set(xlabel='Centre separation (model units)',ylabel='Energy above centred core',
          title='Separating opposite halves')
    a.legend(loc='lower right')
    t = read('channels')
    data = t[(t['gravity']==0)&(t['parent']=='mixed')]
    bars = b.barh(['Twelve singles','Two groups','Four pairs + four singles'],data['cost']*1000,
                  color=['#007768','#007768','#bc5525'])
    b.axvline(0,color='#334455',lw=.8)
    b.bar_label(bars,fmt='%+.2f',padding=3)
    b.set(xlabel='Energy change × 1,000',title='Splitting the mixed one-third core',xlim=(-4.8,19.5))
    b.invert_yaxis()
    for ax in (a,b):
        ax.spines[['top','right']].set_visible(False)
    fig.suptitle('Flat space with axis locking')
    fig.savefig(out/'separation.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    run()
    check_plot()
