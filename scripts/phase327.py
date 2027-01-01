"""Fixed-radius charge crossing and constrained energy tests."""
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigvalsh, eigh
from scipy.optimize import brentq, minimize
from scipy.special import expit
from phase326 import lattice, G, T, spectrum
from phase318 import metric
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase327'
pi = np.pi
out.mkdir(exist_ok=True,parents=True)


def green(n,R):
    h = int(np.ceil(R))
    xyz = np.indices((2*h+1,)*3).reshape(3,-1).T-h
    xyz = xyz[np.linalg.norm(xyz,axis=1)<R]
    k = 2*pi*np.arange(n)/n
    p = np.ix_(k,k,k)
    d = [np.sin(t) for t in p]+[sum(np.cos(t) for t in p)-4]
    den = sum(t*t for t in d)
    delta = (xyz[:,None]-xyz[None,:]).transpose(2,0,1)
    B = sum(np.kron(np.fft.ifftn(t/den)[tuple(delta)],m) for t,m in zip(d,[*T,G[0]]))
    assert np.max(abs(B-B.conj().T))<1e-12
    r = np.linalg.norm(xyz,axis=1)
    M = np.einsum('ij,jab->iab',xyz/np.maximum(r[:,None],1e-12),G[1:])
    def test(width,full=False):
        a = .5*pi*np.clip((1-r/R)/width,0,1)
        W = np.repeat(np.sqrt(2*np.sin(a)),8)
        A = B*W[:,None]*W[None,:]
        for j,t in enumerate(a):
            sl = slice(j*8,j*8+8)
            A[sl,sl] += np.sin(t)*G[0]-np.cos(t)*M[j]
        i = len(A)//2
        if full:
            e = eigvalsh(A,check_finite=False)
            return int(sum(e>0)-i),float(min(abs(e)))
        return eigvalsh(A,subset_by_index=[i-1,i-1],check_finite=False)[0]
    return test


def volume():
    rows = []
    for R in (2.5,3.5):
        for n in (5,7,9,13,21,33):
            if n<2*R: continue
            test = green(n,R)
            thin = test(.2,True)[0]
            wide,gap = test(.55,True)
            linear = test(1.,True)[0]
            roots = [None,None]
            if n in (5,9,21,33) and wide==1:
                for i,(l,r) in enumerate(((.2,.55),(.55,1.))):
                    if test(l)*test(r)<0:
                        roots[i] = brentq(test,l,r,xtol=1.e-8)
            if n<=7:
                e = solve(n,R,.55)
                assert (e<0).sum()-len(e)//2==wide
            rows.append([n,R,thin,wide,linear,*roots,gap])
            print(rows[-1],flush=True)
    save(out,'volume','n radius thin wide linear lower_crossing upper_crossing schur_margin',rows)


def crossing_check():
    test = green(33,3.5)
    rows = [[d,*test(d,True)] for d in (.3267,.327,.4,.7,.847,.8473)]
    assert [r[1] for r in rows]==[0,1,1,1,1,0]
    save(out,'crossing','width excess schur_margin',rows)


@lru_cache(None)
def basis(n,rotation):
    # Joint eigenvectors of spatial reflections times i G_i T_i.
    mirrors = np.array([1j*G[i+1]@T[i] for i in range(3)])
    _,V = eigh(sum(2**i*m for i,m in enumerate(mirrors)))
    signs = np.rint(np.diagonal(V.conj().T@mirrors@V,axis1=1,axis2=2).real).astype(int)
    B = np.zeros((n,n))
    for j in range(n//2):
        B[j,j] = B[n-1-j,j] = B[j,n-1-j] = 2**-.5
        B[n-1-j,n-1-j] = -2**-.5
    if n%2:
        B[n//2,n//2] = 1
    U = sp.csr_matrix(V)
    for i in range(3):
        U = sp.kron(sp.csr_matrix(B),U,format='csr')
    idx = np.indices((n,n,n,8)).reshape(4,-1)
    s = np.where(idx[:3]<(n+1)//2,1,-1)*signs[:,idx[3]]
    code = s[0]*s[1]+2*s[2] if rotation else s[0]+2*s[1]+4*s[2]
    return [U[:,code==j] for j in np.unique(code)]


def solve(n,R,d,j=None,vectors=False,H=None):
    if H is None:
        H = lattice(n,R,width=d,warp=j)
    E,Q = [],[]
    norm = 0.
    for U in basis(n,bool(j)):
        A = (U.getH()@H@U).toarray()
        norm += np.vdot(A,A).real
        if vectors:
            e,q = eigh(A,check_finite=False)
            Q.append(U@q)
        else:
            e = eigvalsh(A,check_finite=False)
        E.append(e)
    np.testing.assert_allclose(norm,np.vdot(H.data,H.data).real,rtol=1.e-12)
    E = np.concatenate(E)
    if vectors:
        order = np.argsort(E)
        return E[order],np.hstack(Q)[:,order]
    return np.sort(E)

def sites(n):
    return np.linalg.norm(np.indices((n,)*3)-(n-1)/2,axis=0)


@lru_cache(None)
def vacuum(n,j):
    return solve(n,0,1,j)


def cost(n,R,d,j):
    r = sites(n)
    F = pi*np.clip((1-r/R)/d,0,1)
    xyz = np.indices(r.shape)-(n-1)/2
    U = np.concatenate([np.cos(F)[None],xyz*np.sin(F)/np.maximum(r,1e-14)])
    N = np.ones_like(r) if j is None else metric(r.ravel(),j)[1].reshape(r.shape)
    sigma = sum(np.sum((U-np.roll(U,-1,axis=i+1))**2*(N+np.roll(N,-1,axis=i))/2)
                for i in range(3))/(32*pi*pi)
    return sigma,np.sum(1-np.cos(F))


@lru_cache(None)
def coefficient(n):
    p = np.ix_(*([2*pi*np.arange(n)/n]*3))
    W = 3-sum(np.cos(k) for k in p)
    E = np.sqrt((1+W)**2+sum(np.sin(k)**2 for k in p))
    return 4*np.mean(W/E)


@lru_cache(None)
def energy(n,R,d,j=None):
    e = solve(n,R,d,j)
    a = vacuum(n,j)
    i = len(a)//2
    assert (a<0).sum()==i and min(abs(e))>1.e-10
    sigma,defect = cost(n,R,d,j)
    neutral = sum(e[:i]-a[:i])
    grand = np.minimum(e,0).sum()-a[:i].sum()
    c = int((e<0).sum()-i)
    if j is None:
        assert grand>=coefficient(n)*defect-1.e-8
    return [n,R,d,str(j),c,e[i],sigma,neutral,neutral+sigma,
            neutral+sigma+e[i],grand+sigma,a[i],sum(expit(-e)-expit(-a)),
            coefficient(n)*defect if j is None else None]


columns = 'n R width spin charge level sigma sea neutral plus_one open free modular flat_floor'


def scans():
    samples = []
    for n,radii in [(7,(1.,1.5,2.,2.5,3.,3.25,3.5)),(6,(.7,1.,1.5,2.,2.5,3.))]:
        for R in radii:
            for d in (.2,.4,.55,.7,.85,1.):
                samples.append(energy(n,R,d))
            print(n,R,flush=True)
    save(out,'surface',columns,samples)
    rows = []
    for j in (None,0.,.25,-.25):
        for R,d in ((1.,1.),(2.,.55),(2.5,.55),(2.5,.58),(2.5,.61),(2.5,1.)):
            rows.append(energy(5,R,d,j))
    save(out,'clocks',columns,rows)
    rows = []
    for n,R,d in ((5,2.5,.55),(7,2.5,.55),(7,3.5,.55),(9,3.5,.55),(9,3.5,1.)):
        rows.append(energy(n,R,d))
    save(out,'checks',columns,rows)


def profiles():
    rows = []
    for n,R in [(5,2.5),(7,2.5),(7,3.5)]:
        e,Q = solve(n,R,.55,vectors=True)
        i = len(e)//2
        a = (abs(Q[:,:i])**2).sum(axis=1).reshape(-1,8).sum(axis=1)-4
        b = (abs(Q[:,i])**2).reshape(-1,8).sum(axis=1)
        assert abs(sum(a))<1.e-9 and abs(sum(b)-1)<1.e-10
        assert np.linalg.norm(lattice(n,R,width=.55)@Q[:,i]-e[i]*Q[:,i])<1.e-10
        r = sites(n).ravel()
        for x in np.unique(r):
            sel = r==x
            rows.append([n,R,x,sel.sum(),sum(a[sel]),sum(b[sel]),sum(a[r<=x]+b[r<=x]),
                         sum(a[r<=x])+(e[i]<0)*sum(b[r<=x])])
        del Q
    save(out,'profile','n R r sites sea orbital cumulative_plus cumulative_open',rows)


def validate():
    for j in (None,.25):
        e = solve(5,2.5,.55,j)
        np.testing.assert_allclose(e,spectrum(5,2.5,width=.55,warp=j),atol=1.e-10)
    assert coefficient(5)>2
    print('validated',flush=True)

def relax():
    rows = []
    for n,R,j in [(5,2.5,None),(5,2.5,0.),(6,3.,None)]:
        r = sites(n).ravel()
        xyz = np.indices((n,)*3).reshape(3,-1).T-(n-1)/2
        unit = xyz/np.maximum(r[:,None],1.e-12)
        N = np.ones_like(r) if j is None else metric(r,j)[1]
        radii = np.unique(r[(r>0)&(r<R)])
        initial = pi*np.clip((1-radii/R)/.55,0,1)
        ids = np.array([np.where(radii==t)[0][0] if t in radii else len(radii)+int(t>0)
                        for t in r])
        base = lattice(n,0,warp=j)
        a = vacuum(n,j)
        i = len(a)//2
        def objective(x,sector,record=False):
            F = np.r_[x,pi,0.][ids]
            U = np.column_stack([np.cos(F),unit*np.sin(F)[:,None]])
            delta = -U.copy()
            delta[:,0] += 1
            H = base+sum(sp.kron(sp.diags(N*delta[:,l]),G[l],format='csr') for l in range(4))
            e = solve(n,R,1,j,H=H)
            edges = np.arange(len(r)).reshape((n,)*3)
            sigma = 0.
            for l in range(3):
                other = np.roll(edges,-1,axis=l).ravel()
                sigma += np.sum((U-U[other])**2*(N+N[other])[:,None])/(64*pi*pi)
            value = (e[:i]-a[:i]).sum()+sigma
            c = int((e<0).sum()-i)
            value += {'open':np.minimum(e,0).sum()-e[:i].sum(),'fixed':e[i]}[sector]
            if record:
                rows.append([n,str(j),sector,len(rows),value,c,e[i],sigma,*x,*([None]*(6-len(x)))])
            return value
        for sector in ('open','fixed'):
            first = objective(initial,sector,True)
            np.testing.assert_allclose(first,energy(n,R,.55,j)[10 if sector=='open' else 9],atol=1.e-8)
            res = minimize(lambda x:objective(x,sector),initial,method='L-BFGS-B',
                           bounds=[(0,pi)]*len(initial),callback=lambda x:objective(x,sector,True),
                           options={'eps':1.e-5,'ftol':1.e-10,'gtol':.0001,'maxiter':35})
            print(n,j,sector,res.fun,res.message,flush=True)
            assert res.success and res.fun<first
            objective(res.x,sector,True)
    save(out,'relax','n spin sector row energy open_charge level sigma F1 F2 F3 F4 F5 F6',rows)

def populations():
    rows = []
    for n,R,d,j in [(5,2.5,.55,None),(5,2.5,.55,0.),(7,3.5,.55,None),(7,3.5,1.,None)]:
        e = solve(n,R,d,j)
        a = vacuum(n,j)
        for beta in (.25,1,4,16,64,256,4096):
            f = expit(-beta*e)
            excess = np.sum(f-expit(-beta*a))
            variance = np.sum(f*(1-f))
            delta = np.sum(np.logaddexp(0,-beta*a)-np.logaddexp(0,-beta*e))/beta
            rows.append([n,R,d,str(j),beta,excess,variance,delta])
        assert abs(excess-((e<0).sum()-len(e)//2))<1.e-9
        assert abs(delta+cost(n,R,d,j)[0]-energy(n,R,d,j)[10])<1.e-8
    save(out,'populations','n R width spin beta excess variance fermion_grand_potential',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    read = lambda name: np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',')
    fig,(a,b) = plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
    s = read('surface')
    for d,color in [(1.,'#405778'),(.55,'#007670')]:
        u = s[(s['n']==7)&(s['width']==d)]
        a.plot(u['R'],u['open'],'o-',label=f'Width {d:g}',color=color)
        mask = u['charge']==1
        a.scatter(u['R'][mask],u['open'][mask],s=145,facecolors='none',edgecolors='#c35413',lw=2)
    a.set(xlabel='Texture radius',ylabel='Energy above vacuum',title='Contraction lowers the energy')
    a.legend()
    a.text(.03,.61,'Orange circles mark\nextra occupation',transform=a.transAxes,color='#aa4200')
    p = read('profile')
    p = p[(p['n']==7)&(p['R']==3.5)]
    b.step(p['r'],p['cumulative_open'],where='post',color='#007670',lw=2,label='Total excess')
    b.step(p['r'],np.cumsum(p['orbital']),where='post',color='#405778',ls='--',label='Added orbital')
    b.step(p['r'],np.cumsum(p['sea']),where='post',color='#c35413',label='Sea rearrangement')
    b.set(xlabel='Distance from centre',ylabel='Cumulative excess number',title='Where the extra unit resides')
    b.legend(loc='center right')
    for ax in (a,b):
        ax.grid(alpha=.2)
    fig.suptitle('Fixed 7³ lattice, flat background, zero chemical potential')
    fig.savefig(out/'energy.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    validate()
    profiles()
    scans()
    relax()
    populations()
    volume()
    crossing_check()
    plot()
