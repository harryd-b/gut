"""Modular calibration and integer transport controls. No experimental constants."""
from phase256abc import np,save,out,csv
from scipy.linalg import expm,logm


def modular():
    # One exact conditional link example: two directed links sharing
    # the same two nodes. Zero charge implies equal circulating flows.
    w=np.array([2.,4.,2.])**2
    rho=np.diag(w/w.sum())
    K=-logm(rho)
    A=np.array([[0.,1,0],[1,0,1],[0,1,0]])
    s=.37
    base=expm(1j*s*K)@A@expm(-1j*s*K)
    for eps in (.25,.5,1.,2.):
        H=eps*K
        state=expm(-H/eps)
        U=expm(1j*H*s/eps)
        err=np.linalg.norm(U@A@U.conj().T-base)
        assert err<1e-12 and np.linalg.norm(state-rho)<1e-12
        yield eps,s/eps,H[0,0]-H[1,1],np.linalg.norm(base-A),err


def photon(v):
    # Coarse Gaussian extension: imagine D is a canonical momentum.
    for L in (8,16,24,48,96):
        k=2*np.sin(np.pi/L)
        for z in (.5,1.,2.):
            cov=np.diag([z/(2*k),k/(2*z)])
            assert abs(np.linalg.det(cov)-.25)<1e-12
            yield L,k,z,v,cov[1,1],k/(2*v)


def transport():
    with (out.parent/'phase216'/'transport.csv').open() as f:
        for row in csv.DictReader(f):
            if row['grid']!='64': continue
            w=float(row['integral'])
            n=round(w)
            assert abs(n-w)<1e-5 and n==int(float(row['expected']))
            for m in (1,2,3):
                turns=np.exp(2j*np.pi*m*n)
                assert abs(turns-1)<1e-12
                yield row['path'],row['cut'],w,n,m,m*n,m==1,abs(turns-1)


def paths():
    # Up to three edge-disjoint paths from (0,0,0) to (3,0,0).
    # Also use up to three parallel cycles to store a completed pump.
    L=8
    for n in (1,2,3):
        for sign in (-1,1):
            F=np.zeros((3,L,L,L),int)
            F[0,:3,0,0]=sign
            for j in range(1,n):
                F[j,0,0,0]=sign
                F[j,3,0,0]=-sign
                ix=[0,slice(0,3),0,0]
                ix[j+1]=1
                F[tuple(ix)]=sign
            def div(X):return sum(X[j]-np.roll(X[j],1,axis=j) for j in range(3))
            q=div(F)
            assert q[0,0,0]==sign*n and q[3,0,0]==-sign*n and np.count_nonzero(q)==2
            T=np.zeros_like(F)
            T[0,:,:n,0]=sign
            assert not div(T).any() and np.all(T[0].sum((1,2))==sign*n)
            yield n,sign,q[0,0,0],q[3,0,0],T[0,0].sum(),np.max(abs(F))


if __name__=='__main__':
    save('modular','energy_per_nat wave_time_for_same_action gap change defect',modular())
    save('transport','path cut measured_degree degree multiplier flux primitive phase_error',transport())
    save('paths','multiplier sign source sink cycle max_face',paths())
    a=np.genfromtxt(out/'extension'/'vacuum_summary.csv',names=True,delimiter=',')
    save('photon','L k z static_model photon_D_variance z_needed',photon(a[-1]['v']))
    b=np.genfromtxt(out/'extension'/'fits.csv',names=True,delimiter=',')
    save('coefficients','L minimum vacuum_coeff pair_coeff pair_stderr ratio ratio_stderr',
         ([r['L'],r['minimum'],r['predicted']/(4*np.pi),r['fitted']/(4*np.pi),
           r['stderr']/(4*np.pi),r['ratio'],r['ratio_stderr']] for r in b))

    # Secondary two-distance test. No regression or intercept.
    def contrast():
        data=np.genfromtxt(out/'extension'/'visits.csv',names=True,delimiter=',',dtype=int)
        stats=np.genfromtxt(out/'extension'/'correlations.csv',names=True,delimiter=',')
        for row in a:
            L=row['L']
            def read(d):
                p=data[(data['L']==L)&(data['x']==0)&(data['y']==0)&(data['z']==d)]
                c=stats[(stats['L']==L)&(stats['x']==0)&(stats['y']==0)&(stats['z']==d)]
                return p['visits'].reshape(24,2).sum(1)/c['multiplicity'][0],c['G'][0]
            near,g1=read(2)
            far,g2=read(L/2)
            diff=np.log(near/far)
            v=row['v']
            yield L,g1-g2,(g1-g2)/v,(g1-g2)*row['stderr']/v**2,diff.mean(),diff.std(ddof=1)/np.sqrt(24)
    save('contrast','L delta_G predicted predicted_se measured measured_se',contrast())
