"""Spectrum first. No particle masses enter the field or level solvers."""
from pathlib import Path
import numpy as np
from scipy.integrate import solve_bvp, simpson, cumulative_simpson
from scipy.linalg import eigh_tridiagonal
from phase208_modes import symbols, kernel
from phase161 import save, trial, qp
from phase195 import alpha, params
from phase282core import solve, assess

data = Path(__file__).resolve().parents[1]/'data'
out = data/'phase319'
pi = np.pi


def modes():
    rows = []
    for axis in (np.array([0.,0.,1.]),np.array([.36,.48,.8])):
        for k in (.4,1.,2.):
            for m2 in (0.,.5,1.):
                w = np.sqrt(k*k+m2)
                fields = list(symbols(axis,w/k))
                _,P,_,R,_ = fields[-1]
                fields.append(('massive',P*k*k-np.eye(4),np.zeros((4,0)),R,[-1,0,1]))
                for name,M,G,U,target in fields:
                    Q = kernel(np.vstack([M,G.T]))
                    assert kernel(M).shape[1]==Q.shape[1]+G.shape[1]
                    D = Q.T@U@Q
                    assert np.linalg.norm(U@Q-Q@D)<1e-10
                    weights = np.sort(np.angle(np.linalg.eigvals(D))/.61)
                    expected = target if m2==int(name=='massive') else []
                    np.testing.assert_allclose(weights,expected,atol=1e-10)
                    rows.append([axis[2],k,w,m2,name,len(weights),' '.join(str(round(x)) for x in weights)])
    save(out,'modes','axis_z k omega mass_squared sector physical rotation_weights',rows)


def deform(y,F,V,b,profile,epsilon):
    # Evaluate a finite deformation in Cartesian target components.
    # Radial electric field solves Gauss on each solid angle. Its energy
    # bounds the relaxed electrostatic energy from above.
    x = np.exp(y)
    p = epsilon*profile
    dp = np.gradient(p,y,edge_order=2)
    s,c = np.sin(F),np.cos(F)
    zero = np.zeros_like(y)
    total = flux = 0.
    nodes,weights = np.polynomial.legendre.leggauss(8)
    for z,w in zip(nodes,weights):
        t = np.sqrt(1-z*z)
        U = np.stack([c,s*t,p*t,s*z],axis=1)
        Y = np.stack([-s*V,c*V*t,dp*t,c*V*z],axis=1)
        T = np.stack([zero,s*z,p*z,-s*t],axis=1)
        P = np.stack([zero,-p,s,zero],axis=1)
        norm2 = (U*U).sum(axis=1)
        grad = sum(((d*d).sum(axis=1)-(U*d).sum(axis=1)**2/norm2)/norm2 for d in (Y,T,P))
        density = -2*np.linalg.det(np.stack([U,Y,T,P],axis=1))/(pi*norm2**2)
        Q = cumulative_simpson(density,x=y,initial=0)
        flux += w*Q[-1]/2
        total += w*(simpson(x*grad+Q*Q/x,x=y)+Q[-1]**2/x[-1])/4
    assert abs(flux-b)<1e-6
    return total,flux


def winding(b,lo,hi,tol,twists,checks):
    # F starts at b*pi. Enclosed degree is b-(F-sin(2F)/2)/pi.
    def q(F):
        return b-(F-.5*np.sin(2*F))/pi
    def rhs(y,z):
        F,V = z
        return np.array([V,np.sin(2*F)+q(F)*qp(F)*np.exp(-2*y)-V])
    def bc(a,c):
        return [a[1]-a[0]+b*pi,c[1]+2*c[0]]
    y = np.linspace(np.log(lo),np.log(hi),801)
    seed = b*trial(np.exp(y)/(.45*np.sqrt(b)))
    sol = solve_bvp(rhs,bc,y,seed,tol=tol,max_nodes=50000)
    assert sol.success,(b,sol.message)
    y = np.linspace(y[0],y[-1],32001)
    x = np.exp(y)
    F,V = sol.sol(y)
    grad = simpson(x*(V**2+2*np.sin(F)**2),x=y)+lo*V[0]**2+2*hi*F[-1]**2
    coul = simpson(q(F)**2/x,x=y)+b*b/hi
    charge = simpson(qp(F)*V,x=y)
    assert abs(charge-b)<1e-6 and abs(grad/coul-1)<1e-5
    assert np.max(V)<1e-7
    # Second variation in y after removing exp(y) weight, Dirichlet cutoffs.
    W = .25+2*np.cos(2*F)+(qp(F)**2-q(F)*2*np.sin(2*F)/pi)/x**2
    # Exploratory transverse variation delta U=(0,h(r) axis cross n).
    # A rigid rotation has h=sin(F), a Jacobi field even across internal nodes.
    Wt = .25+2*np.cos(F)**2-V**2-q(F)*np.sin(2*F)/(pi*x**2)
    for step in (8,4,2):
        d = 1/(step*(y[1]-y[0]))**2
        a = Wt[::step][1:-1]+2*d
        z,U = eigh_tridiagonal(a,-d*np.ones(len(a)-1),select='i',select_range=(0,3))
        twists.append([b,lo,hi,step,*z])
        assert abs(z[b-1])<.001 and np.sum(z<-.001)==b-1,z
        if step==2 and hi==120 and b>1:
            args = (y[::step],F[::step],V[::step],b)
            for i in range(b-1):
                h = np.r_[0,U[:,i],0]/np.sqrt(x[::step])
                h /= max(abs(h))
                initial,_ = deform(*args,h,0.)
                expected = z[i]*simpson(h*h*x[::step],x=y[::step])/3
                for eps in (.02,.01):
                    final,flux = deform(*args,h,eps)
                    coeff = (final-initial)/eps**2
                    assert coeff<0 and abs(coeff/expected-1)<.01,(coeff,expected)
                    checks.append([b,i,eps,flux,initial,final,coeff,expected])
    def minimum(step):
        d = 1/(step*(y[1]-y[0]))**2
        a = W[::step][1:-1]+2*d
        return eigh_tridiagonal(a,-d*np.ones(len(a)-1),select='i',
                                select_range=(0,0),eigvals_only=True)[0]
    return [b,lo,hi,charge,.5*(grad+coul),abs(grad/coul-1),minimum(8),minimum(4),
            max(sol.rms_residuals)]


def families():
    rows,twists,checks = [],[],[]
    for b in (1,2,3):
        for args in [(1e-4,60,2e-7),(5e-5,120,1e-8)]:
            v = winding(b,*args,twists,checks)
            rows.append(v+[v[4]/(b*(rows[0][4] if rows else v[4]))])
            print(rows[-1],flush=True)
        assert abs(rows[-1][4]/rows[-2][4]-1)<1e-5
    save(out,'winding','B lo hi flux E virial lower_coarse lower_fine residual E_over_B_E1',rows)
    save(out,'twists','B lo hi stride first second third fourth',twists)
    save(out,'deformations','B direction amplitude degree before after coefficient predicted',checks)


def rotor():
    P = np.loadtxt(data/'phase195/profile.csv',delimiter=',',skiprows=1)[-1]
    result,links = [],[]
    for measure,j in [(1,.5),(0,.5),(1,0.),(1,1.5)]:
        for cells,edge in [(12000,120),(24000,120),(36000,150)]:
            du = edge**1.5/cells
            s = ((np.arange(cells)+.5)*du)**(2/3)
            faces = (np.arange(cells+1)*du)**(2/3)
            L,V,rot = params(P,s,j,1)
            weight = L**(1.5*measure)
            face = (2*alpha/3*(P[3]*faces**3+P[4]*faces/3))**(1.5*measure)
            face[0] = 0
            face[-1] *= 2
            factor = 9/(8*alpha*P[5]*du**2)
            a = factor*(face[:-1]+face[1:])/weight+V+rot
            c = -factor*face[1:-1]/np.sqrt(weight[1:]*weight[:-1])
            E,U = eigh_tridiagonal(a,c,select='i',select_range=(0,5),tol=1e-13)
            Y = a[:,None]*U
            Y[:-1] += c[:,None]*U[1:]
            Y[1:] += c[:,None]*U[:-1]
            err = np.linalg.norm(Y-U*E,axis=0)/E
            assert max(err)<1e-7
            S = U.T@(s[:,None]*U)
            for i,e in enumerate(E):
                result.append([measure,j,cells,edge,i,e,e/E[0],S[i,i],err[i]])
                if cells==36000:
                    for h in range(i):
                        links.append([measure,j,i,h,e-E[h],abs(S[i,h]),abs(U[:,i]@U[:,h])])
            if cells==12000:
                first = E
            else:
                np.testing.assert_allclose(E,first,rtol=5e-5)
        print(measure,j,E,E/E[0],flush=True)
    save(out,'levels','measure j cells edge n E E_over_ground mean_size residual',result)
    save(out,'transitions','measure j upper lower gap size_overlap identity_overlap',links)


def compare():
    # PDG 2025 summary tables. Only read the finished model spectra here.
    P = np.genfromtxt(out/'levels.csv',delimiter=',',names=True)
    P = P[(P['measure']==1)&(P['j']==.5)&(P['cells']==36000)]
    masses = np.array([.51099895000,105.6583755,1776.93])
    target = masses/masses[0]
    ratio = P['E_over_ground'][:3]
    # Exploratory spacing-only test. Allow every mass ordering, no flavour labels.
    from itertools import permutations
    spacings = []
    for order in permutations(range(3)):
        e = ratio[list(order)]
        if e[1]>e[0]:
            delta = (e[1]**2-e[0]**2)/abs(e[2]**2-e[1]**2)
            obs = 7.50e-5/(2.451e-3 if e[2]>e[1] else 2.527e-3)
            spacings.append([*order,delta,obs])
    save(out,'spacing','n1 n2 n3 model_delta21_over_abs32 observed',spacings)
    save(out,'comparison','level pdg_MeV observed_ratio model_ratio calibrated_MeV required_relative_rate',
         [[i,masses[i],target[i],ratio[i],ratio[i]*masses[0],target[i]/ratio[i]] for i in range(3)])
    twins = np.genfromtxt(data/'phase282/twins.csv',delimiter=',',names=True)[-2:]
    live = np.genfromtxt(data/'phase288/pairs.csv',delimiter=',',names=True)
    live = live[np.isclose(live['s'],.25)&np.isclose(live['kappa'],.19)]
    assert len(live)>0
    print('twin ratio',twins[1]['massRatio']/twins[0]['massRatio'],live[0])
    # Same primitive degree rule for all electric charges, both signs.
    rows = []
    for k in range(1,7):
        B = np.array([-3*k,0,2*k,-k])
        sign = (-1.)**B
        assert sign[1]==sign[2]==1
        rows.append([k,*B,*sign])
    save(out,'rotation','k B_lepton B_neutral B_up B_down sign_lepton sign_neutral sign_up sign_down',rows)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b) = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    for v,color,label in [(target,'#ad4822','Charged leptons'),(ratio,'#007669','Size levels')]:
        a.semilogy([1,2,3],v,'o-',lw=2,color=color,label=label)
    a.set(xticks=[1,2,3],xlabel='Ordered state',ylabel='Mass or energy / first value',
          title='Fixed charge and half spin',ylim=(.6,6500))
    a.legend()
    t = np.genfromtxt(out/'twists.csv',delimiter=',',names=True)
    t = t[(t['hi']==120)&(t['stride']==2)]
    b.axhline(0,color='#667581',lw=1)
    for row in t:
        for i,col in enumerate(('first','second','third')):
            y = row[col]
            b.scatter(row['B']+.12*(i-1),y,color='#ad4822' if y<-.001 else '#007669',s=55)
    b.set(xticks=[1,2,3],xlabel='Winding degree',ylabel='Static Hessian eigenvalue',
          title='Internal twist at fixed degree',xlim=(.5,3.5))
    fig.savefig(out/'spectrum.png',dpi=150)
    plt.close(fig)


def overlaps():
    rows = []
    seed = None
    for s in (1.,.75,.5,.25,.125):
        seed = solve(s,5e-5,80,1e-8,seed)
        d,_ = assess(seed,s,5e-5,80)
        rows.append([d[key] for key in ('s','degree','massRatio','alphaModel','boundFine','virial')])
    save(out,'couplings','share degree mass_ratio residue radial_bound virial',rows)


if __name__=='__main__':
    out.mkdir(exist_ok=True)
    modes()
    families()
    rotor()
    overlaps()
    compare()
