"""Regulator audit and independent two-map continuum controls."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigvalsh
from phase161 import save
from phase326 import G, lattice
from phase327 import solve as levels, sites, coefficient
from phase282gravity import solve, step, record
from phase284stability import hessian
from phase294rotation import solve as rotate

pi = np.pi
out = Path(__file__).resolve().parents[1]/'data'/'phase328'
out.mkdir(exist_ok=True,parents=True)


def continuum():
    rows = []
    for lo,hi,tol,n in [(1e-4,40,2.e-7,1000),(5e-5,80,2.e-8,2400)]:
        for s in (0.,.25,.75):
            sol = solve(s,lo,hi,tol)
            for k in (.05,.10):
                sol = step(s,k,lo,hi,tol,sol)
                a = record(s,k,lo,hi,sol)
                eig = hessian(None,hi,n,True,sol.sol,k,rate=0.,share=s)
                rot = rotate(100*s,k,2*n,hi,profile=sol.sol)
                assert abs(a['degree']-1)<1e-5 and abs(rot['balance'])<1e-6
                rows.append([hi,s,k,a['massRatio'],a['half'],a['center'],a['minN'],eig,
                             rot['inertia'],rot['noDrag'],rot['central'],rot['dipole'],
                             rot['massless'],rot['massive'],rot['balance'],s/(4*pi)])
                print(rows[-1][:9],flush=True)
    save(out,'cores','outer s gravity mass radius clock minN radial inertia frozen_drag central_drag dipole J_EM J_massive J_error alpha',rows)
    a,b = np.split(np.array(rows),2)
    np.testing.assert_allclose(a[:,3:7],b[:,3:7],rtol=1.e-4)
    np.testing.assert_allclose(a[:,7:9],b[:,7:9],rtol=.03)

def model(n,R,d,mirror=1):
    xyz = np.indices((n,)*3).reshape(3,-1).T-(n-1)/2
    r = sites(n).ravel()
    F = pi*np.clip((1-r/R)/d,0,1) if R else np.zeros_like(r)
    U = np.column_stack([np.cos(F),xyz*(np.sin(F)/np.maximum(r,1e-12))[:,None]])
    U[:,1] *= mirror
    X = sum(sp.kron(sp.diags(U[:,i]),G[i],format='csr') for i in range(4))
    # Positive Wilson Laplacian. Reorient its mass axis at both link endpoints.
    fixed = lattice(n,R,width=d,mirror=mirror)
    naive = lattice(n,R,width=d,mirror=mirror,w=0.)
    W = (naive-fixed)@sp.kron(sp.eye(len(U)),G[0])
    aligned = naive-(W@X+X@W)/2
    return U,[fixed,aligned,naive]


def split(n,U):
    p = np.ix_(*([2*pi*np.arange(n)/n]*3))
    W = 3-sum(np.cos(k) for k in p)
    E = np.sqrt((1+W)**2+sum(np.sin(k)**2 for k in p))
    x,m = np.unique(U[:,0],return_counts=True)
    total = sum(4*c*np.mean(E-np.sqrt(E*E-2*W*(1-u))) for u,c in zip(x,m))
    assert total>=coefficient(n)*np.sum(1-U[:,0])-1.e-9
    return total


def orbit_check():
    n = 4
    U,models = model(n,2.,.55)
    A = sp.kron(sp.eye(n**3),G[0])
    X = sum(sp.kron(sp.diags(U[:,i]),G[i]) for i in range(4))
    W = (models[2]-models[0])@A
    kin = models[2]+X
    R = sp.kron(sp.eye(n**3),np.cos(.37)*np.eye(8)+np.sin(.37)*G[1]@G[0])
    rotated = R@X@R.getH()
    H = kin-rotated-(W@rotated+rotated@W)/2
    assert sp.linalg.norm(H-R@models[1]@R.getH())<1.e-10
    assert sp.linalg.norm(kin-rotated-W@A-R@models[0]@R.getH())>1
    # Compare chiral frame transport with the very same vacuum Hamiltonian.
    star = sp.kron(sp.eye(n**3),np.linalg.multi_dot(list(G)))
    I = sp.eye(len(U)*8)
    S = (I+star+X@A@(I-star))/2
    assert sp.linalg.norm(S@A@S.getH()-X)<1.e-10
    assert sp.linalg.norm(S@S.getH()-I)<1.e-10
    vac = lattice(n,0)
    np.testing.assert_allclose(eigvalsh((S@vac@S.getH()).toarray()),
                               eigvalsh(vac.toarray()),atol=1.e-10)


def compare():
    orbit_check()
    rows = []
    for n in (5,6,7):
        vac = model(n,0,1)[1]
        assert sp.linalg.norm(vac[0]-vac[1])<1.e-12
        ref = [levels(n,0,1,H=h) for h in vac]
        for R,d in ((n/2,.55),(n/2,1.),(2.,.55)):
            U,models = model(n,R,d)
            local = split(n,U)
            for i,(label,H) in enumerate(zip(('fixed','aligned','naive'),models)):
                e = levels(n,R,d,H=H)
                excess = int((e<0).sum()-len(e)//2)
                sea = np.minimum(e,0).sum()-np.minimum(ref[i],0).sum()
                uniform = local if i==0 else 0.
                assert min(abs(e))>1.e-8
                if n==5 and R==2.5 and d==.55:
                    m = model(n,R,d,-1)[1][i]
                    np.testing.assert_allclose(levels(n,R,d,H=m),-e[::-1],atol=1.e-10)
                rows.append([n,R,d,label,excess,min(abs(e)),sea,uniform,sea-uniform])
    save(out,'regulators','n R width model excess gap sea local remainder',rows)
    old = np.genfromtxt(out.parent/'phase327/checks.csv',names=True,delimiter=',')
    np.testing.assert_allclose(rows[0][6],old[0]['open']-old[0]['sigma'],atol=1.e-8)

def rotation():
    rows = []
    for R,d in ((0.,1.),(2.5,.55),(2.5,1.)):
        for name,H in zip(('fixed','aligned'),model(5,R,d)[1]):
            e,V = levels(5,R,d,H=H,vectors=True)
            m = (e<0).sum()
            # Full target rotation of the occupied Slater determinant.
            gen = 1j*G[1]@G[2]/2
            vec = V[:,:m].reshape(-1,8,m)
            J = np.einsum('xam,ab,xbm->',vec.conj(),gen,vec,optimize=True).real
            phase = (-1.)**m*np.exp(2j*pi*J)
            assert abs(J)<1.e-9
            rows.append([R,d,name,m,m-500,J,phase.real,phase.imag])
    save(out,'turn','R width model occupied excess generator phase_real phase_imag',rows)


def arbitrary():
    rng = np.random.default_rng(328)
    rows = []
    for n in (3,4):
        vac = lattice(n,0,w=0.)
        A = sp.kron(sp.eye(n**3),G[0])
        K = vac+A
        W = (vac-lattice(n,0))@A
        for case in range(3):
            U = rng.normal(size=(n**3,4))
            U /= np.linalg.norm(U,axis=1)[:,None]
            X = sum(sp.kron(sp.diags(U[:,i]),G[i]) for i in range(4))
            for t in (0.,.5,1.):
                H = -X+t*(K-(W@X+X@W)/2)
                e = eigvalsh(H.toarray())
                assert min(abs(e))>=1-t/2-1.e-10 and (e<0).sum()==4*n**3
                rows.append([n,case,t,min(abs(e)),1-t/2])
    save(out,'gap','n sample continuation min_abs floor',rows)


def information():
    rows = []
    for q in (.2,.5,.9):
        C = q*np.arctanh(q)
        U = model(5,2.5,.55)[0].reshape(5,5,5,4)
        links = sum(np.sum(1-(U*np.roll(U,1,axis=i)).sum(axis=-1)) for i in range(3))
        sigma = sum(np.sum((U-np.roll(U,1,axis=i))**2) for i in range(3))/(32*pi*pi)
        assert np.isclose(links/(16*pi*pi),sigma)
        rows.append([q,C,C*links,1/(16*pi*pi*C),sigma])
    save(out,'information','contrast C link_entropy conversion sigma',rows)

def velocity():
    rows = []
    for n in (5,6,7):
        K = lattice(n,0,w=0.)+sp.kron(sp.eye(n**3),G[0])
        H = model(n,n/2,.55)[1][1]
        for v in (1.,1.4,1.5,2.,3.,4.):
            e = levels(n,0,1,H=H+(v-1)*K)
            rows.append([n,v,min(abs(e)),int((e<0).sum()-len(e)//2),max(0.,1-v*v/2)])
    save(out,'velocity','n velocity gap excess lower_bound',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    read = lambda name: np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    fig,(a,b) = plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    d = read('regulators')
    r = d[(d['model']=='fixed')&(d['width']==.55)&(d['R']==d['n']/2)]
    a.bar([5,6,7],r['local'],color='#206480',label='Uniform orientation cost')
    a.bar([5,6,7],r['remainder'],bottom=r['local'],color='#d07b28',label='Remainder')
    a.set(xticks=[5,6,7],xlabel='Sites per axis, radius = half the side',ylabel='Vacuum-subtracted sea energy',title='Fixed-axis lattice regulator')
    a.legend()
    t = read('cores')
    for s,col in zip([0.,.25,.75],['#206480','#d07b28','#008273']):
        r = t[(t['outer']==80)&(t['s']==s)]
        b.plot(r['gravity'],r['mass'],'o-',label='Neutral' if not s else f'Charged, s = {s}',color=col)
    b.set(xlabel='Gravity strength',ylabel='Mass in continuum units',title='Separate two-map continuum model',
          xticks=[.05,.10],xlim=(.045,.105),ylim=(.105,.18))
    b.legend(loc='lower left')
    for ax in (a,b):
        ax.spines[['top','right']].set_visible(False)
    fig.savefig(out/'comparison.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    compare()
    rotation()
    arbitrary()
    information()
    velocity()
    continuum()
    plot()
