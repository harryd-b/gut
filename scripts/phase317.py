"""Physical checks of the archived actions. No fitted scattering parameters."""
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from phase177 import generator, grid, march, wr, profile, charge
from phase161 import save

data = Path(__file__).resolve().parents[1]/'data'
out = data/'phase317'
pi = np.pi
mu = np.genfromtxt(data/'phase204/mass.csv',delimiter=',',names=True)['rest'][-1]
# CODATA 2022. These constants calibrate the comparison only.
alpha,me,mp,compton = .0072973525643,9.1093837139e-31,2.176434e-8,3.8615926744e-13
ell = alpha*mu*compton


def scales(sol):
    def read(name):
        return np.genfromtxt(data/'phase314'/(name+'.csv'),delimiter=',',names=True,
                             dtype=None,encoding='utf8')
    p = read('profiles')
    rows = []
    for row in read('background'):
        k = row['k']
        if k==0:
            continue
        a = p[p['label']==row['label']]
        N = (a['speed']/a['lapse'])**2
        mass = a['r']*(1-N)/(2*np.sqrt(4*pi*k))
        assert np.min(np.diff(mass))>-1e-10
        rows.append([row['label'],k,row['center'],a['r'][-1],mass[-1],mass[-1]*mp/me])
    save(out,'gravity','label kappa central_lapse radius enclosed_planck enclosed_electrons',rows)
    kappa = (me/mp)**2/(alpha*mu**2)
    radii = []
    for n in (40001,80001):
        y = np.linspace(-12,10,n)
        x = np.exp(y)
        F,V = sol.sol(y)
        Q = charge(F)
        E = cumulative_simpson(.5*x*(V**2+2*np.sin(F)**2+(Q/x)**2),x=y,initial=0)
        assert abs(E[-1]+.5/x[-1]-mu)<1e-8
        rms = np.sqrt(simpson(x**2*(-2*np.sin(F)**2/pi)*V,x=y))
        for fraction in (.5,.9,.99):
            radii.append([n,fraction,np.interp(fraction,Q,x)*ell,
                          np.interp(fraction*mu,E,x)*ell,rms*ell])
        deficit = kappa*simpson(V**2,x=y)
    np.testing.assert_allclose(np.array(radii[:3])[:,2:],np.array(radii[3:])[:,2:],rtol=2e-6,atol=0)
    save(out,'radii','samples fraction charge_m energy_m rms_charge_m',radii)
    save(out,'units','mu ell_m kappa lapse_deficit thomson_m2',
         [[mu,ell,kappa,deficit,8*pi/3*(ell/mu)**2]])


def release():
    # Right half-space momentum rate, measured on the midplane.
    # Average the relative rotation over azimuth around the separation axis.
    rows = []
    for n in (48,96):
        z,w = np.polynomial.legendre.leggauss(n)
        t = (1+z)/2
        for d in (4,8,16,32):
            r = d*t/(1-t)
            weight = pi*r*d*w/(1-t)**2
            def gradients(side):
                p = np.column_stack([r,0*r,side*d/2+0*r])
                R = np.linalg.norm(p,axis=1)
                u = p/R[:,None]
                return p/R[:,None]**3,(np.eye(3)-3*u[:,:,None]*u[:,None,:])/R[:,None,None]**3
            E,P = gradients(1)
            H,Q = gradients(-1)
            em = weight@(np.sum(E*H,axis=1)-2*E[:,2]*H[:,2])
            np.testing.assert_allclose(em*d*d,4*pi,rtol=1e-10)
            for name,diag in [('aligned',[1,1,1]),('pi_z',[-1,-1,1]),('pi_x',[0,0,-1])]:
                cross = P*Q*np.array(diag)[None,:,None]
                force = weight@(2*cross[:,:,2].sum(axis=1)-cross.sum(axis=(1,2)))
                if name=='aligned':
                    assert abs(force*d**4)<1e-8
                else:
                    assert abs(force*d**4)>1
                for sign in (-1,1):
                    rows.append([n,d,name,sign,sign*force,sign*force*d**4,sign*em,sign*em*d*d])
    a = np.array([row[4:] for row in rows])
    np.testing.assert_allclose(*np.split(a,2),atol=1e-10,rtol=1e-10)
    save(out,'release','nodes separation rotation degree_product sigma sigma_d4 maxwell maxwell_d2',rows)


def basis(sign):
    U = np.eye(3)
    U[:2,:2] = np.linalg.eigh([[4,-sign*2*np.sqrt(2)],[-sign*2*np.sqrt(2),2]])[1]
    return U


def scatter(sol,k,R,h,start,free=False):
    # Regular subspace, reconditioned by right basis changes.
    nodes = np.r_[np.geomspace(start,2,round(np.log(2/start)/h),endpoint=False),
                  np.geomspace(2,8,round(3/h),endpoint=False),
                  np.arange(8,R,min(4*h,.025)),float(R)]
    x = grid(nodes)
    a = generator(x,sol.sol(np.log(x)),j=1)
    if free:
        a[:]=0
        a[:,:3,3:]=np.eye(3)
        a[:,3:,:3]=np.diag([0.,6.,2.])/x[:,None,None]**2
    b = np.eye(3) if free else basis(-1)
    y = np.tile(np.vstack([b*start,b*[1,3,2]]),(len(k),1,1))
    for i in range(0,len(x)-1,80):
        y = march(x[i:i+81],a[i:i+81],k,y)
        y = np.linalg.qr(y)[0]
    w = 1j/k/R
    P = np.stack([np.ones_like(w),1+3*w+3*w*w,1+w],axis=1)
    D = 1j*k[:,None]*P-np.stack([0*w,3*w+6*w*w,w],axis=1)/R
    b = np.eye(3) if free else basis(1)
    G = np.concatenate([b*P[:,None,:],b*D[:,None,:]],axis=1)*np.exp(1j*k*R)[:,None,None]
    H = wr(G,y)
    return -H.conj()@np.linalg.inv(H)


def waves(sol):
    k = np.array([.0001,.0002,.0005,.001,.002,.01,.02,.04,.08,.16,.32])
    rows = []
    for R,h,start in [(64,.003125,4e-6),(128,.0015625,2e-6),(128,.00078125,1e-6),
                      (256,.00078125,1e-6)]:
        S = scatter(sol,k,R,h,start)
        free = scatter(sol,k,R,h,start,True)
        flux = abs(S@S.conj().transpose(0,2,1)-np.eye(3)).max(axis=(1,2))
        symmetry = abs(S-S.transpose(0,2,1)).max(axis=(1,2))
        err = abs(free-np.diag([-1,-1,1])).max(axis=(1,2))
        ratio = (3*mu*abs(S[:,2,2]-1)/(4*k))**2
        conv = abs(S[:,0,2])**2+abs(S[:,1,2])**2
        assert max(flux.max(),symmetry.max(),err.max())<1e-8
        if R>=128:
            assert abs(ratio[2]-1)<3e-5
        if R==256:
            print('outer effect',abs(ratio-previous).max())
            np.testing.assert_allclose(ratio,previous,atol=1e-5,rtol=0)
        previous = ratio
        print(R,ratio,conv,flux.max(),symmetry.max(),err.max(),flush=True)
        for i,v in enumerate(k):
            rows.append([R,h,start,v,v/(alpha*mu),S[i,2,2].real,S[i,2,2].imag,ratio[i],conv[i],
                         flux[i],symmetry[i],err[i]])
    save(out,'waves','R h start k energy_over_rest realE imagE elastic_over_Thomson conversion flux reciprocity free_error',rows)


def figure():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b) = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    r = np.genfromtxt(out/'radii.csv',delimiter=',',names=True)[-3:]
    y = np.arange(3)
    for i,(tag,color) in enumerate([('charge','#047674'),('energy','#b85521')]):
        v = r[tag+'_m']*1e15
        bars = a.barh(y+.32*i,v,.31,label=tag.title(),color=color)
        a.bar_label(bars,fmt='%.2f',padding=3)
    a.set(yticks=y+.16,yticklabels=['50%','90%','99%'],xlim=(0,178),
          title='Radius enclosing each fraction',xlabel='Radius (fm), electron calibration')
    a.invert_yaxis()
    a.legend(loc='upper right')
    f = np.genfromtxt(out/'release.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    p = f[(f['nodes']==96)&(f['degree_product']==1)&(f['rotation']=='pi_z')]
    for name,label,color in [('maxwell','Maxwell control','#047674'),('sigma','Rotated winding tail','#b85521')]:
        b.loglog(p['separation']/4,p[name]/p[name][0],'o-',label=label,color=color)
    b.set(title='Initial force relative to first sample',xlabel='Separation ratio',ylabel='Force ratio')
    b.set_xticks([1,2,4,8],labels=['1','2','4','8'])
    b.minorticks_off()
    b.grid(alpha=.2)
    b.legend()
    fig.savefig(out/'electron.png',dpi=160)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(exist_ok=True)
    sol = profile()
    scales(sol)
    release()
    waves(sol)
    figure()
