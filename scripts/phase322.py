"""Constrained initial data on prescribed stationary metrics. Units of Phase 321."""
from pathlib import Path
from fractions import Fraction
from math import gcd
import numpy as np
from scipy.special import sph_harm_y
from scipy.linalg import solve_banded, expm
from scipy.optimize import minimize_scalar
from scipy.integrate import simpson, cumulative_simpson, quad
from scipy.spatial.transform import Rotation
from phase161 import save
from phase307 import gamma
from phase318 import metric

out = Path(__file__).resolve().parents[1]/'data'/'phase322'
pi = np.pi
tetra = 1j*np.sqrt(3)
backgrounds = {'flat':None,'static':0.,'plus':.25,'minus':-.25}


def geometry(x,j):
    if j is None:
        return np.ones_like(x),np.ones_like(x),np.zeros_like(x)
    return metric(x,j)


def angular(a,n,L,vertex=False):
    mu,weight = np.polynomial.legendre.leggauss(n)
    theta = np.arccos(mu)
    phi = 2*pi*np.arange(2*n)/(2*n)
    z = np.tan(theta[:,None]/2)*np.exp(1j*phi)
    if vertex:
        # Rotate the physical z axis onto a vertex and choose the matching
        # target axis. Use the same symmetry for the charge and frame axes.
        axis = np.ones(3)/np.sqrt(3)
        A = Rotation.from_rotvec(np.arccos(axis[2])*np.array([-1.,1.,0.])/np.sqrt(2)).as_matrix()
        unit = np.stack([2*z.real,2*z.imag,1-abs(z)**2],axis=2)/(1+abs(z)**2)[:,:,None]
        xyz = unit@A.T
        dx = np.cross(axis,xyz)
        z = (xyz[:,:,0]+1j*xyz[:,:,1])/(1+xyz[:,:,2])
        dz = (dx[:,:,0]+1j*dx[:,:,1]-z*dx[:,:,2])/(1+xyz[:,:,2])
    if a is None:
        p,q,d = z,np.ones_like(z),z
    else:
        p,q = a*z*z-1,z**3-a*z
        d = z*(2*a*z*q-p*(3*z*z-a))
    den = (abs(p)**2+abs(q)**2)**2
    J = (1+abs(z)**2)**2*abs(d/z)**2/den
    H = 4*abs(p*q)**2/den
    C = -4*np.real(np.conj(p*q)*d)/den
    S = 4*abs(d)**2/den
    if vertex:
        R = p/q
        dR = d*dz/(z*q*q)
        Y = target(xyz.reshape(-1,3)).reshape(xyz.shape)
        Taxis = target(axis[None,:])[0]
        val = np.stack([2*dR.real,2*dR.imag,-2*(R.conj()*dR).real],axis=2)
        tangent = (val-2*Y*(R.conj()*dR).real[:,:,None])/(1+abs(R)**2)[:,:,None]
        local = np.cross(Taxis,Y)
        H = (local*local).sum(axis=2)
        C = -(local*tangent).sum(axis=2)
        S = (tangent*tangent).sum(axis=2)
        np.testing.assert_allclose(S,J*(1-mu**2)[:,None],atol=1e-8)
        T = Rotation.from_rotvec(2*pi*Taxis/3).as_matrix()
        third = target(xyz.reshape(-1,3)@Rotation.from_rotvec(2*pi*axis/3).as_matrix().T)
        assert min(abs(third-Y.reshape(-1,3)@U).max() for U in (T,T.T))<1e-9
    mean = lambda t: .5*weight@t.mean(axis=1)
    G = np.array([[mean(H),mean(C)],[mean(C),mean(S)]])
    assert abs(mean(J)-(1 if a is None else 3))<1e-8
    fourier = np.fft.fft(np.stack([J,H,C]),axis=2)/(2*n)
    powers = []
    for l in range(L+1):
        m = np.arange(l+1)
        Y = sph_harm_y(l,m[:,None],theta[None,:],0.).real*np.sqrt(4*pi)
        modes = .5*np.einsum('mi,aim,i->am',Y,fourier[:,:,:l+1],weight)
        powers.append((2*modes@modes.conj().T-np.outer(modes[:,0],modes[:,0].conj())).real)
    return G,np.array(powers)


class Slice:
    def __init__(self,j,h,L):
        y = np.arange(-18+h,20,h)
        r = np.exp(y)
        f,N,w = geometry(r,j)
        self.y,self.h,self.r,self.f,self.N,self.w = y,h,r,f,N,w
        # Gauss operator conjugated by r^{-1/2} on both sides.
        fe,ne,_ = geometry(np.exp(np.r_[y-h/2,y[-1]+h/2]),j)
        t = np.sqrt(fe)/ne/h**2
        self.bands = []
        for l in range(L+1):
            main = t[:-1]*np.exp(-h/2)+t[1:]*np.exp(h/2)+l*(l+1)/(N*np.sqrt(f))
            self.bands.append(np.array([-t[:-1],main,-t[1:]]))

    def trial(self,R,ang,I3,Jz,rich=True,p=2.5,cut=False):
        G,powers = ang
        h,r,f,N,w = self.h,self.r,self.f,self.N,self.w
        y = self.y-np.log(R)
        s = 1/np.cosh(p*y)
        velocity = -p*s
        if cut:
            t = np.clip(np.log(r/100)/np.log(2),0.,1.)
            mask = 1-t**3*(10-15*t+6*t*t)
            F = 2*np.arctan(np.exp(-p*y))
            velocity = mask*velocity-30*F*t*t*(1-t)**2/np.log(2)
            s = np.sin(F*mask)
        grad = h*np.sum(r*N/np.sqrt(f)*(f*velocity**2+6*s*s))/(8*pi)
        a = r**3*s*s/(4*pi*np.sqrt(f))
        basis = np.stack([np.ones_like(y),np.tanh(y),1/np.cosh(y)],axis=1)[:,:3 if rich else 1]
        # velocities are relative to the normal, ordered by generator then basis.
        m = basis.shape[1]
        moment = np.kron(G,(h*a)@basis)
        M = np.kron(G,basis.T@((h*a*N)[:,None]*basis))
        shift = np.kron(G[1],(h*a*w)@basis)
        D = -2*velocity*s*s/pi
        assert abs(h*sum(D)-1)<1e-8
        src = np.column_stack([D,a[:,None]*basis])/np.sqrt(r[:,None])
        Q = np.zeros((1+2*m,1+2*m))
        idx = [0]+list(range(1,m+1))*2
        for band,P in zip(self.bands,powers):
            sol = solve_banded((1,1),band,src,check_finite=False)
            Q += np.repeat(np.repeat(P,[1,m,m],axis=0),[1,m,m],axis=1)*(h/(8*pi)*(src.T@sol))[np.ix_(idx,idx)]
        beta = -1/6
        H = M+2*Q[1:,1:]
        rhs = -shift-2*beta*Q[0,1:]
        assert np.min(np.linalg.eigvalsh(H))>0
        K = np.block([[H,moment.T],[moment,np.zeros((2,2))]])
        v = np.linalg.solve(K,np.r_[rhs,I3,Jz])[:-2]
        np.testing.assert_allclose(moment@v,[I3,Jz],atol=1e-9,rtol=0)
        charge = np.r_[beta,v]
        electric = charge@Q@charge
        kinetic = .5*v@M@v
        drag = shift@v
        total = grad+kinetic+electric+drag
        assert electric>0 and total>0
        return [total,grad,kinetic,electric,drag]

    def best(self,ang,I,J,rich=True):
        res = minimize_scalar(lambda x:self.trial(np.exp(x),ang,I,J,rich)[0],
                              bounds=(-2,2),method='bounded',options={'xatol':2e-6})
        assert res.success and abs(res.x)<1.99
        R = np.exp(res.x)
        return [R,*self.trial(R,ang,I,J,rich)]


def cores():
    rows,grams = [],[]
    cases = {'tetra':tetra,'vertex':tetra,'real+':tetra+.15,'real-':tetra-.15,
             'imag+':tetra+.15j,'imag-':tetra-.15j}
    for n,L,h in [(40,12,.04),(72,24,.02)]:
        for name,a in {**cases,'round':None,'axial':0j}.items():
            G,P = angular(a,n,L,name=='vertex')
            gram = np.linalg.det(G)
            grams.append([n,name,G[0,0],G[0,1],G[1,1],gram])
            if name in ('round','axial'):
                assert abs(gram)<1e-8
                continue
            assert gram>0
            for control,j in backgrounds.items():
                op = Slice(j,h,L)
                for I in (-.5,.5):
                    for direction in (1,-1):
                        # Rotate the target by pi about x at fixed laboratory generator.
                        A = np.diag([direction,1])
                        D = np.diag([1,1,direction])
                        ang = (A@G@A,D@P@D)
                        result = op.best(ang,I,.5)
                        rows.append([n,L,h,name,control,I,.5,3,*result,direction])
                        if name=='tetra':
                            rigid = op.best(ang,I,.5,False)
                            assert rigid[1]>=result[1]-1e-8
                            rows.append([n,L,h,name,control,I,.5,1,*rigid,direction])
                            if control=='flat' and direction==1:
                                old = op.best(ang,I,I*G[0,1]/G[0,0],False)
                                ref = np.genfromtxt(out.parent/'phase321/orientation.csv',delimiter=',',names=True)
                                target = ref[ref['I3']==I][-1]
                                np.testing.assert_allclose(old[:2],[target['R'],target['energy']],rtol=3e-5)
        print('finished',n,flush=True)
    save(out,'grams','n shape internal cross spatial determinant',grams)
    save(out,'cores','n cutoff step shape background I3 Jz basis R E gradient kinetic electric shift target_axis',rows)
    half = len(rows)//2
    np.testing.assert_allclose(np.array([r[8:10] for r in rows[:half]]),
                               np.array([r[8:10] for r in rows[half:]]),rtol=.001)


def compare():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    def read(name):
        return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    table,cloud = read('cores'),read('shell')
    rows = []
    for n,L,h in [(40,12,.04),(72,24,.02)]:
        for shape,a in [('tetra',tetra),('vertex',tetra),('real+',tetra+.15)]:
            G,P = angular(a,n,L,shape=='vertex')
            for control,j in backgrounds.items():
                r = table[(table['n']==n)&(table['background']==control)&(table['shape']==shape)&(table['basis']==3)]
                def best(I):
                    options = r[r['I3']==I]
                    return options[np.argmin(options['E'])]
                charged,neutral = best(-.5),best(.5)
                axis = neutral['target_axis']
                A,D = np.diag([axis,1]),np.diag([1,1,axis])
                op = Slice(j,h,L)
                compact = op.trial(neutral['R'],(A@G@A,D@P@D),.5,.5,cut=True)[0]
                cost = cloud[(cloud['background']==control)&(cloud['radius']==10000)&(cloud['nodes']==4001)]['total'][0]
                saving = charged['E']-compact-cost
                assert saving>0
                rows.append([n,shape,control,charged['E'],neutral['E'],compact,cost,saving])
    np.testing.assert_allclose([r[-1] for r in rows[:12]],[r[-1] for r in rows[12:]],rtol=.001)
    save(out,'comparison','n shape background charged neutral compact_neutral remote_shell saving',rows)
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
    for key,label,color in [('flat','Flat','#ad4822'),('plus','Rotating','#007669')]:
        r = cloud[(cloud['nodes']==4001)&(cloud['background']==key)]
        a.semilogx(r['radius'],r['R_total'],'o-',label=label,color=color)
    a.set(title='One unit of charge at zero axial momentum',xlabel='Shell radius R',ylabel='R × shell energy')
    a.legend()
    data = np.array([v[3:] for v in rows if v[0]==72 and v[1]=='vertex'])
    x = np.arange(4)
    b.bar(x-.17,data[:,0]-data[:,2],width=.34,color='#007669',label='Core energy released')
    b.bar(x+.17,data[:,3],width=.34,color='#ad4822',label='Shell cost at R = 10,000')
    b.set(xticks=x,xticklabels=['Flat','Static','+ twist','− twist'],ylabel='Model energy',ylim=(0,.034),
          title='Threefold axis, fixed axial momentum')
    b.legend(fontsize=9)
    fig.savefig(out/'locking.png',dpi=150)
    plt.close(fig)


def shell():
    rows = []
    for nodes in (2001,4001):
        u = np.linspace(1.,2.,nodes)
        t = pi*(u-1)
        for control,j in backgrounds.items():
            for R in 10.**np.arange(1,7):
                f,N,w = geometry(R*u,j)
                chi = 4*np.sin(t)**4/R
                d = 16*pi*np.sin(t)**3*np.cos(t)/R
                grad = R*simpson(u*u*N*np.sqrt(f)*d*d,x=u)/(8*pi)
                inertia = R**3*u*u*np.sin(chi)**2/(4*pi*N*np.sqrt(f))
                L = simpson(inertia,x=u)
                Q = -cumulative_simpson(inertia,x=u,initial=0)/L
                assert abs(Q[-1]+1)<1e-10
                def tail(v):
                    if v==0:
                        return 1.
                    f0,n0,_ = geometry(R/v,j)
                    return n0/np.sqrt(f0)
                electric = (simpson(Q*Q*N/(u*u*np.sqrt(f)),x=u)+quad(tail,0,.5)[0])/(8*pi*R)
                total = grad+.5/L+electric
                rows.append([nodes,control,R,Q[-1],0,grad,.5/L,electric,total,R*total])
    np.testing.assert_allclose([r[-1] for r in rows[:24]],[r[-1] for r in rows[24:]],rtol=1e-8)
    assert max(abs(r[-1]-9.639705) for r in rows if r[2]==1e6)<.0001
    save(out,'shell','nodes background radius Q Jz gradient kinetic electric total R_total',rows)


def target(n):
    z = (n[:,0]+1j*n[:,1])/(1+n[:,2])
    R = (tetra*z*z-1)/(z**3-tetra*z)
    return np.column_stack([2*R.real,2*R.imag,1-abs(R)**2])/(1+abs(R)**2)[:,None]


def closures():
    rng = np.random.default_rng(322)
    n = rng.normal(size=(64,3))
    n /= np.linalg.norm(n,axis=1)[:,None]
    Y = target(n)
    rows = []
    for label,axis,angle in [('vertex',np.ones(3)/np.sqrt(3),2*pi/3),
                             ('z_half',np.array([0,0,1.]),pi),
                             ('z_third',np.array([0,0,1.]),2*pi/3)]:
        R = Rotation.from_rotvec(axis*angle).as_matrix()
        Z = target(n@R.T)
        u,_,v = np.linalg.svd(Z.T@Y)
        T = u@np.diag([1.,1.,np.linalg.det(u@v)])@v
        err = np.max(abs(Z-Y@T.T))
        angle2 = Rotation.from_matrix(T).magnitude()
        rows.append([label,angle,angle2,err,T[2,2]])
        if label!='z_third':
            assert err<1e-10 and abs(angle-angle2)<1e-10
        else:
            assert err>.01
    save(out,'closure','axis spatial_angle fitted_target_angle max_error target_z_projection',rows)
    periods = []
    for k in range(-5,7):
        if gcd(k,3)!=1:
            continue
        beta = Fraction(k,3)-Fraction(1,2)
        periods.append([k,str(beta),str(beta+Fraction(1,2)),str(beta-Fraction(1,2)),
                        str(-3*beta+Fraction(1,2)),str(-3*beta-Fraction(1,2))])
    save(out,'periods','k beta upper1 lower1 upper_minus3 lower_minus3',periods)


def modular():
    T = .5j*gamma[1]@gamma[2]
    rows = []
    for q in (.2,.5,.8):
        b = np.arctanh(q)
        for label,X in [('vacuum',gamma[0]),('equator',gamma[1])]:
            K = -b*X
            rho = (np.eye(4)+q*X)/4
            for scale in (1.,2.):
                U = expm(1j*scale*K)
                W = expm(1j*scale*T)
                stationary = np.linalg.norm(U@rho@U.conj().T-rho)
                moved = np.linalg.norm(W@rho@W.conj().T-rho)
                overlap = abs(np.trace(K@T))
                assert max(stationary,overlap)<1e-12
                assert (moved>1e-5)==(label=='equator')
                rows.append([q,label,scale,stationary,moved,overlap,pi/b])
    save(out,'modular','q point parameter state_change target_change generator_overlap adjoint_period',rows)


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    cores()
    shell()
    closures()
    modular()
    compare()
