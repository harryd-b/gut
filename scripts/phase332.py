"""Information-algebra counterexample and smooth product-target controls."""
from itertools import combinations
import numpy as np
from scipy.linalg import block_diag,expm
from phase307 import gamma,generator
from phase235_core import A,L
from phase331 import f,cap,save
from phase332bridge import out,run
from scipy.optimize import brentq

pi = np.pi


def patterns():
    data = np.genfromtxt(out.parent/'phase329/signs.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
    S = np.array([[1 if x=='+' else -1 for x in word] for word in data['pattern']]).T
    assert S.shape==(12,11) and np.linalg.matrix_rank(S)==7
    np.testing.assert_array_equal(S.sum(axis=0),[12]+[0]*10)
    return S


def algebra(S):
    basis = [np.eye(4)]
    for k in range(1,5):
        for which in combinations(gamma,k):
            basis.append(np.linalg.multi_dot(which) if k>1 else which[0])
    assert np.linalg.matrix_rank(np.array(basis).reshape(16,-1))==16
    eig,O = np.linalg.eigh(L)
    assert sum(abs(eig)<1e-8)==1
    rows = []
    # The same axis at each point, two different site angles.
    for angle in (.35,.75,1.05):
        F = angle+.23*S[:,1]
        U = np.column_stack([np.cos(F),np.sin(F),np.zeros((12,2))])
        X = np.einsum('ia,ajk->ijk',U,gamma)
        for t in (0.,.025):
            rho = (block_diag(*[np.eye(4)+.5*x for x in X])+t*np.kron(A,np.eye(4)))/48
            assert np.isclose(np.trace(rho),1)
            assert np.linalg.eigvalsh(rho)[0]>0
            K = generator(rho)
            unit = expm(1j*.7*K)
            P = np.diag(np.repeat(np.arange(12)==0,4).astype(float))
            spread = np.linalg.norm((np.eye(48)-P)@unit@P)
            Y = np.array([4*np.trace(rho[4*i:4*i+4,4*i:4*i+4]@gamma[1]).real*12
                          for i in range(12)])/2
            np.testing.assert_allclose(Y,U[:,1],atol=1.e-12)
            power = np.array([np.sum((O[:,abs(eig-l)<1.e-7].T@Y)**2) for l in (0,4,6,8)])
            assert min(power[[0,3]])>1.e-4
            err = np.linalg.norm(unit@rho@unit.conj().T-rho)
            assert err<1.e-12
            rows.append([angle,t,np.linalg.eigvalsh(rho)[0],*power,spread,err])
    save(out,'algebra','angle hopping least_weight P0 P4 P6 P8 spread stationarity',rows)


def mul(a,b):
    return np.r_[a[0]*b[0]-a[1:]@b[1:],a[0]*b[1:]+b[0]*a[1:]+np.cross(a[1:],b[1:])]


def smooth(S):
    # Determinants of the derivative at a generic point, using a local orthonormal frame.
    rng = np.random.default_rng(332)
    rows = []
    for case in range(8):
        pts = rng.normal(size=(11,4))
        pts /= np.linalg.norm(pts,axis=1)[:,None]
        tangent = rng.normal(size=(11,3,3))
        if case<2:
            tangent[:] = 0
            tangent[case] = np.eye(3)
        vols = []
        for signs in S:
            u = np.eye(4)[0]
            du = np.zeros((3,4))
            for x,v,s in zip(pts,tangent,signs):
                dx = np.array([mul(x,np.r_[0,a]) for a in v])
                mask = np.array([1,s,s,s])
                du = np.array([mul(a,x*mask)+mul(u,b*mask) for a,b in zip(du,dx)])
                u = mul(u,x*mask)
            assert np.isclose(u@u,1) and np.max(abs(du@u))<1.e-10
            vols.append(np.linalg.det(np.vstack([u,du])))
        if case<2:
            np.testing.assert_allclose(vols,S[:,case],atol=1.e-10)
        rows.append([case,np.linalg.det(tangent[0]),np.mean(vols)])
    save(out,'density','case direct mean_site',rows)
    assert max(abs(a-b) for _,a,b in rows)>1.e-3
    # Graph automorphism of order three with four three-cycles.
    p = np.array([3,7,11,4,0,8,1,6,9,5,2,10])
    np.testing.assert_array_equal(A[p][:,p],A)
    np.testing.assert_array_equal(p[p[p]],np.arange(12))
    assert np.all(p!=np.arange(12))
    rows = []
    for i,col in enumerate(S.T):
        hits = S.T@col[p]
        assert max(abs(hits))==12
        j = np.argmax(abs(hits))
        rows.append([i,j,int(np.sign(hits[j])),col.mean()])
    save(out,'thirds','index rotated_index orientation flux',rows)
    phase = 2*pi/3
    R = np.array([[np.cos(phase),-np.sin(phase)],[np.sin(phase),np.cos(phase)]])
    rows = []
    for q in (1/12,.25,1/3,np.sqrt(2)/4,.5,2/3):
        t = brentq(lambda x:cap(x)-q,0,pi)
        def pair(x):
            return np.sin(t)*np.array([np.cos(x),np.sin(x)])
        err = max(np.linalg.norm(pair(x+phase)-R@pair(x)) for x in np.linspace(0,2*pi,41))
        assert err<1.e-12
        floor = 4*pi*f*f*min(q,1-q)
        rows.append([q,t,err,floor,floor/(1+10/pi)])
    save(out,'bounds','fraction theta C3_error direct_floor product_floor',rows)


def check():
    d = np.genfromtxt(out/'gravity.csv',names=True,delimiter=',')
    blocks = np.split(d,4)
    for a,b in zip(blocks[1:3],blocks[2:]):
        print('max differences',[(key,max(abs(a[key]-b[key]))) for key in ('ADM','length','min_lapse')])
        for key in ('ADM','length','min_lapse'):
            np.testing.assert_allclose(a[key],b[key],atol=.0002,rtol=.005)
    tab = blocks[-1][:15].reshape(5,3)
    slope = np.diff(tab[:,0]['gradient'])/np.diff(tab[:,0]['D'])
    np.testing.assert_allclose(slope,.09301914935,rtol=.001)
    assert np.all(np.diff(tab['ADM'],axis=0)>0)
    save(out,'couplings','g alpha ADM lapse',[[a['g'],a['g']**2/(4*pi),a['ADM'],a['min_lapse']]
                                             for a in blocks[-1] if a['q']==1/3 and a['kappa']==.05 and a['D']==4])
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b) = plt.subplots(1,2,figsize=(10.5,4.35),layout='constrained')
    for col,color in zip(tab.T,['#405578','#008274','#ae4d21']):
        a.plot(col['length'],col['ADM'],'o-',label=f"κ = {col['kappa'][0]:g}",color=color)
        b.plot(col['D'],col['length'],'o-',color=color)
    a.set(xlabel='Proper length along the axis',ylabel='Estimated mass at infinity',title='Energy of the full configuration')
    b.set(xlabel='Coordinate separation',ylabel='Proper length along the axis',title='Effect of the spatial metric')
    a.legend()
    for ax in (a,b):
        ax.grid(alpha=.22)
        ax.spines[['top','right']].set_visible(False)
    fig.suptitle('One-third split on a time-symmetric initial slice')
    fig.savefig(out/'gravity.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    S = patterns()
    algebra(S)
    smooth(S)
    run()
    check()
