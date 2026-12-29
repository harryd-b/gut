"""Topology and charge checks plus a conditional two-map static test."""
from pathlib import Path
from itertools import product
from math import gcd
from fractions import Fraction
import numpy as np
from scipy.integrate import simpson
from phase161 import save, qp
from phase282core import solve, assess

out = Path(__file__).resolve().parents[1]/'data'/'phase320'
pi = np.pi


def histories():
    rows = []
    for g in range(2,9):
        # Abelian presentation for unit tangent bundle, last coordinate the fibre.
        relation = [0]*(2*g)+[2-2*g]
        order = gcd(*relation)
        assert order==2*g-2
        # A local 2pi rotation stays inside the kernel of projection to H1.
        for b in (-2,-1,0,1,2):
            rows.append([g,b,len(relation)-1,order,order*2,2**(2*g+1),b%2,b%order])
    save(out,'histories','genus B free_rank fibre_order finite_part_size spin_structures local_turn fibre_transport',rows)


def characters():
    rows = []
    for a,b in product(range(-4,5),repeat=2):
        if gcd(a,b)!=1 or a<0 or (a==0 and b<0):
            continue
        for p,q in product(range(2),repeat=2):
            # Parity on primitive generator of the electric kernel (b,-a).
            odd = (p*b-q*a)%2
            # Exhaust all residues via a Bezout lift of one and kernel shifts.
            i,j = next((x,y) for x,y in product(range(-5,6),repeat=2) if a*x+b*y==1)
            for charge in range(-4,5):
                parity = {(p*(charge*i+k*b)+q*(charge*j-k*a))%2 for k in (0,1)}
                assert len(parity)==1+odd
            descends = int(a+b==0 and (p+q)%2==0)
            assert not (descends and odd)
            rows.append([a,b,p,q,odd,int(p==q),descends])
    save(out,'characters','a b p q neutral_odd swap_preserves_sign descends',rows)
    # Couplings are sampled from an orthonormal rotation of two unit vertices.
    mixes = []
    for t in (0.,.25,.5,1.,2.,np.sqrt(2)):
        M = np.array([[1.,-t],[t,1.]])/np.sqrt(1+t*t)
        np.testing.assert_allclose(M.T@M,np.eye(2),atol=1e-14)
        mixes.append([t,*M[0],M[0].sum(),M[0,0]**2/(4*pi)])
    save(out,'mix','ratio Q1 Q2 Q11 alpha11_single',mixes)


def doublets():
    # Exploratory inverse comparison. Unit splitting fixes the I3 coefficient.
    # No identification of target rotations with weak isospin is assumed.
    rows = []
    for B in range(1,16,2):
        beta = Fraction(1,6*B)
        for b in (B,-3*B):
            high,low = beta*b+Fraction(1,2),beta*b-Fraction(1,2)
            assert b%2==1 and high-low==1
            assert sorted([-high,-low])==[beta*(-b)-Fraction(1,2),beta*(-b)+Fraction(1,2)]
            rows.append([B,str(beta),b,str(high),str(low),int(abs(b)<=3)])
    save(out,'doublets','reference_degree beta B upper lower within_radial_scan',rows)


def partners():
    rows, separation = [],[]
    for lo,hi,tol in [(1e-4,40,2e-7),(5e-5,80,1e-8)]:
        sol = None
        for share,factors in [(.5,1),(0.,2)]:
            sol = solve(share,lo,hi,tol,sol)
            d,_ = assess(sol,share,lo,hi)
            degree = d['degree']
            mass = factors*d['massRatio']
            if factors==1:
                single = mass
            else:
                assert mass<2*single
            assert d['boundFine']>0
            rows.append([hi,1,factors-1,degree*(2-factors)/np.sqrt(2),degree*factors/np.sqrt(2),
                         mass,d['half'],d['boundCoarse'],d['boundFine'],d['virial'],d['bvp']])
        for n,K in [(4001,40.),(8001,80.)]:
            # Fourier transform of one unit density. Positive C-Y multiplier.
            y = np.linspace(np.log(lo),np.log(hi),n)
            F,V = sol.sol(y)[:2]
            x,dq = np.exp(y),qp(F)*V
            k = np.linspace(0,K,round(K/.02)+1)
            form = np.concatenate([simpson(np.sinc(chunk[:,None]*x/pi)*dq,x=y,axis=1)
                                   for chunk in np.array_split(k,64)])
            weight = 2/pi*form**2/(1+k*k)
            limit = simpson(weight,x=k)/(8*pi)
            stiffness = simpson(k*k*weight,x=k)/(24*pi)
            assert abs(limit-(d['coulomb']-d['screened'])/(8*pi))<1e-6
            assert abs(stiffness-d['screened']/(24*pi))<1e-6
            for distance in (0.,.01,.1,.25,.5,1.,2.,4.,8.,16.):
                increase = simpson(weight*(1-np.sinc(k*distance/pi)),x=k)/(8*pi)
                assert (distance==0 and increase==0) or increase>0
                separation.append([hi,n,K,distance,mass,increase,limit,stiffness])
    np.testing.assert_allclose(np.array(rows[:2])[:,5:7],np.array(rows[2:])[:,5:7],rtol=1e-5)
    groups = np.array(separation).reshape(4,-1,8)
    for group in groups[:-1]:
        np.testing.assert_allclose(group[:,5:],groups[-1,:,5:],atol=1e-7,rtol=1e-5)
    save(out,'partners','outer B1 B2 massless massive_source mass half radial_coarse radial_fine virial residual',rows)
    save(out,'separation','outer nodes cutoff distance neutral_mass energy_rise frozen_limit stiffness',separation)
    print('binding fraction',1-mass/(2*single),'mass ratio',mass/single)


def figure():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
    for x,y in product(range(-2,3),repeat=2):
        a.scatter(x,y,s=80,facecolor='#bd542d' if x%2 else 'white',edgecolor='#994022',zorder=3)
    a.plot([-2,2],[-2,2],color='#10686a',label='Neutral line')
    a.set(xticks=range(-2,3),yticks=range(-2,3),xlabel='First winding',ylabel='Second winding',
          title='Filled points have odd rotation sign')
    a.set_aspect('equal')
    a.grid(alpha=.2)
    a.legend(loc='upper left')
    r = np.genfromtxt(out/'separation.csv',names=True,delimiter=',')[-10:]
    p = np.genfromtxt(out/'partners.csv',names=True,delimiter=',')
    b.plot(r['distance'],r['neutral_mass']+r['energy_rise'],'o-',color='#10686a',label='Fixed shapes')
    b.axhline(2*p[-2]['mass'],color='#bd542d',ls='--',label='Two isolated relaxed cores')
    b.set(xlabel='Centre separation in inverse vector mass units',ylabel='Energy / vector mass',
          title='Displacing the two cores costs energy')
    b.legend(loc='lower right')
    fig.savefig(out/'partners.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    out.mkdir(exist_ok=True,parents=True)
    histories()
    characters()
    doublets()
    partners()
    figure()
