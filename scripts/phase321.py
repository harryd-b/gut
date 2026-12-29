"""Charge periods and degree-three variational tests. No particle masses as input."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import numpy as np
from scipy.special import sph_harm_y
from scipy.integrate import cumulative_simpson, simpson
from scipy.linalg import solve_banded
from scipy.optimize import minimize
from phase161 import save

out = Path(__file__).resolve().parents[1]/'data'/'phase321'
pi = np.pi


def charges():
    rows = []
    for n in range(1,10):
        for k in range(-n,2*n+1):
            beta = Fraction(k,n)-Fraction(1,2)
            period = (beta+Fraction(1,2)).denominator
            assert period==n//gcd(k,n)
            for B in range(-5,6):
                for offset in range(-3,4):
                    assert (n*(offset+Fraction(B,2)+B*beta)).denominator==1
            rows.append([n,k,str(beta),period,int(n==period),str(beta+Fraction(1,2)),
                         str(beta-Fraction(1,2)),str(-3*beta+Fraction(1,2)),str(-3*beta-Fraction(1,2))])
    save(out,'periods','n k beta minimal_period faithful upper1 lower1 upper_minus3 lower_minus3',rows)
    # Multiplicity of the trivial representation in the tensor product of
    # matched spin and target half-spin lifts on the proper tetrahedral group.
    classes = [(1,0),(3,pi),(8,2*pi/3)]
    assert np.isclose(sum(count*(2*np.cos(angle/2))**2 for count,angle in classes)/12,1)


def angular(a,n,L,rotor=False):
    # W=(a z^2-1)/(z^3-a z), a=i sqrt(3) is tetrahedral.
    mu,weight = np.polynomial.legendre.leggauss(n)
    theta = np.arccos(mu)
    phi = 2*pi*np.arange(2*n)/(2*n)
    z = np.tan(theta[:,None]/2)*np.exp(1j*phi)
    if a is None:
        J = np.ones(z.shape)
    else:
        p,q = a*z*z-1,z**3-a*z
        J = ((1+abs(z)**2)*abs(2*a*z*q-p*(3*z*z-a))/(abs(p)**2+abs(q)**2))**2
    fourier = np.fft.fft(J,axis=1)/(2*n)
    if rotor:
        H = 4*abs(p*q)**2/(abs(p)**2+abs(q)**2)**2
        mean = .5*weight@H.mean(axis=1)
        spin = np.fft.fft(H/mean,axis=1)/(2*n)
    coeff = []
    for l in range(L+1):
        m = np.arange(l+1)
        Y = sph_harm_y(l,m[:,None],theta[None,:],0.).real*np.sqrt(4*pi)
        modes = .5*np.sum(Y*fourier[:,:l+1].T*weight,axis=1)
        if rotor:
            partner = .5*np.sum(Y*spin[:,:l+1].T*weight,axis=1)
            pair = np.stack([modes,partner])
            coeff.append((pair@pair.conj().T*2-np.outer(pair[:,0],pair[:,0].conj())).real)
        else:
            coeff.append(abs(modes[0])**2+2*np.sum(abs(modes[1:])**2))
    if rotor:
        return np.array(coeff),mean
    degree = .5*weight@J.mean(axis=1)
    square = .5*weight@(J**2).mean(axis=1)
    assert abs(degree-(1 if a is None else 3))<1e-7
    return np.array(coeff),degree,square


def radial(B,power,h,share):
    # x=exp(y), u=sqrt(x) potential. Dirichlet walls far from the core.
    y = np.arange(-22+h,18,h)
    x = np.exp(y)
    def energy(v,details=False):
        logR,p = v
        z = p*(y-logR)
        S = 1/np.cosh(z)
        density = (2/pi)*p*S**3
        src = density/np.sqrt(x)
        grad = h*np.sum(x*S*S)*(p*p+2*B)
        dgrad = h*x*S*S
        g = np.array([2*p*np.sum(dgrad*np.tanh(z))*(p*p+2*B),
                      2*np.sum(dgrad*(p-(p*p+2*B)*(y-logR)*np.tanh(z)))])
        field = np.zeros(2)
        response = np.zeros_like(y)
        band = np.full((3,len(x)),-1/h**2)
        for mass,w in enumerate((share,1-share)):
            if not w:
                continue
            for l,c in enumerate(power):
                if c<1e-14:
                    continue
                band[1] = 2/h**2+(l+.5)**2+(mass*x)**2
                u = solve_banded((1,1),band,src,check_finite=False)
                response += w*c*u
                field[mass] += w*c*h*(u@src)
        g += 2*h*np.array([response@(src*3*p*np.tanh(z)),
                            response@(src*(1-3*z*np.tanh(z))/p)])
        if details:
            return grad,*field,h*density.sum(),np.linalg.norm(g)
        return grad+sum(field),g
    opt = minimize(energy,[0.,2.],jac=True,method='L-BFGS-B',bounds=[(-4,3),(.75,6)],
                   options={'ftol':1e-14,'gtol':1e-9})
    grad,coul,yuk,Q,err = energy(opt.x,True)
    assert abs(Q-1)<1e-8 and err<1e-5 and .75<opt.x[1]<6
    return [np.exp(opt.x[0]),opt.x[1],grad,coul,yuk,opt.fun/(8*pi),err]


def shapes():
    cases = {'unit':None,'axis':0j,'tetra':1j*np.sqrt(3)}
    for d in (-.15,.15):
        cases['real'+str(d)] = cases['tetra']+d
        cases['imag'+str(d)] = cases['tetra']+1j*d
        cases['axis_imag'+str(d)] = 1j*d
    rows,angular_rows = [],[]
    for name,a in cases.items():
        for n,L,h in [(40,12,.025),(72,24,.0125)]:
            power,B,I = angular(a,n,L)
            B = int(round(B))
            angular_rows.extend([name,n,L,l,v,I,I-sum(power)] for l,v in enumerate(power))
            if name=='tetra':
                assert abs(I-13.58)<.01 and max(power[1:3])<1e-12
            for share in (1.,.5,0.):
                vals = radial(B,power,h,share)
                ref = next((r[-3] for r in rows if r[0]=='unit' and r[1]==n and r[4]==share),vals[-2])
                rows.append([name,n,L,h,share,B,*vals,vals[-2]/(B*ref)])
                if n==72:
                    coarse = next(r for r in rows if r[0]==name and r[1]==40 and r[4]==share)
                    assert abs(vals[-2]/coarse[-3]-1)<.001
                    if name in ('unit','axis','tetra'):
                        print(name,share,vals[-2],rows[-1][-1],flush=True)
    save(out,'angular','shape n cutoff ell power mean_square remainder',angular_rows)
    save(out,'shapes','shape n cutoff h share degree R p gradient coulomb screened mass grad_norm ratio',rows)


def orientation(p):
    # Gauss-constrained initial data only. Positive map, reverse orientation
    # of the target for B=-3 while keeping the rotation generator fixed.
    rows = []
    for n,L,h in [(40,12,.025),(72,24,.0125)]:
        powers,mean = angular(1j*np.sqrt(3),n,L,True)
        np.testing.assert_allclose(powers[0],[[9,3],[3,1]],atol=1e-8)
        y = np.arange(-22+h,18,h)
        x = np.exp(y)
        S = 1/np.cosh(p*y)
        grad = h*np.sum(x*S*S)*(p*p+6)/(8*pi)
        inertia = mean*h*np.sum(x**3*S*S)/(4*pi)
        radial_rot = x**3*S*S*mean/(4*pi*inertia)
        radial_top = (2/pi)*p*S**3
        np.testing.assert_allclose(h*np.array([radial_top.sum(),radial_rot.sum()]),1,atol=1e-8)
        src = np.stack([radial_top,radial_rot],axis=1)/np.sqrt(x[:,None])
        band = np.full((3,len(x)),-1/h**2)
        terms = []
        for l,P in enumerate(powers):
            band[1] = 2/h**2+(l+.5)**2
            U = solve_banded((1,1),band,src,check_finite=False)
            terms.append(P*(src.T@U)*h/(8*pi))
        for I in (-.5,0.,.5):
            v = np.array([-1/6,I])
            electric = v@np.sum(terms,axis=0)@v
            kinetic = I*I/(2*inertia)
            # Scale x -> R x. Gradient R, electrostatic 1/R, inertia R^3.
            R = np.sqrt((electric+np.sqrt(electric**2+12*grad*kinetic))/(2*grad))
            energy = grad*R+electric/R+kinetic/R**3
            assert abs(grad*R-electric/R-3*kinetic/R**3)<1e-10
            rows.append([n,L,I,I-.5,R,energy,electric/R,v@terms[0]@v/R,
                         v@terms[2]@v/R,kinetic/R**3])
    np.testing.assert_allclose(np.array(rows[:3])[:,4:],np.array(rows[3:])[:,4:],rtol=.001,atol=1e-10)
    save(out,'orientation' if p==2.5 else 'steeper','n cutoff I3 Q R energy electric monopole_energy quadrupole_energy kinetic',rows)


def shell():
    rows = []
    for nodes in [2001,4001]:
        u = np.linspace(1,2,nodes)
        t = pi*(u-1)
        for R in 10.**np.arange(1,7):
            angle = 4*np.sin(t)**4/R
            derivative = 16*pi*np.sin(t)**3*np.cos(t)/R
            gradient = R*simpson(u*u*derivative**2,x=u)/(8*pi)
            density = R**3*u*u*np.sin(angle)**2/(4*pi)
            inertia = simpson(density,x=u)
            q = -cumulative_simpson(density,x=u,initial=0)/inertia
            assert abs(q[-1]+1)<1e-10
            electric = (simpson(q*q/u**2,x=u)+.5)/(8*pi*R)
            total = gradient+.5/inertia+electric
            rows.append([nodes,R,q[-1],gradient,.5/inertia,electric,total,R*total])
    np.testing.assert_allclose(np.array(rows[:6])[:,3:],np.array(rows[6:])[:,3:],rtol=1e-8)
    save(out,'shell','nodes R Q gradient kinetic electric total R_total',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
    rows = np.genfromtxt(out/'shapes.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    for tag,label,color in [('axis','Axial','#a64323'),('tetra','Tetrahedral','#006f6c')]:
        r = rows[(rows['shape']==tag)&(rows['n']==72)]
        a.plot(r['share'],r['ratio'],'o-',label=label,color=color)
    a.axhline(1,ls='--',color='gray',label='Three separate units')
    a.set(xlabel='Massless share',ylabel='Energy / three unit cores',title='Degree-only source',ylim=(.96,1.52))
    a.legend(ncol=2,fontsize=8)
    s = np.genfromtxt(out/'shell.csv',names=True,delimiter=',')[-6:]
    b.loglog(s['R'],s['total'],'o-',color='#006f6c')
    b.set(xlabel='Shell radius',ylabel='Energy at fixed unit charge',title='Gauged orientation without a mass gap')
    b.grid(alpha=.2)
    fig.savefig(out/'charge.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    charges()
    shapes()
    orientation(2.5)
    orientation(3.)
    shell()
    plot()
