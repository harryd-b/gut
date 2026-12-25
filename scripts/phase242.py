"""Dimensionless tests. No measured constants or fitted charge scale."""
import csv
from fractions import Fraction as F
from math import gcd, isclose, log, log2, pi, sqrt, exp, fsum
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/'data'/'phase242'


def write(name,header,rows):
    with (OUT/name).open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def horizon():
    # x = geometric charge squared / geometric mass squared.
    rows=[]
    for x in (1e-8,1e-5,.01,.25,.75,1.):
        s=sqrt(1-x)
        ratio=.5+1/(1+s)
        assert isclose(4-(1+s)**2,2*x*ratio,abs_tol=2e-15)
        # Holding r_plus=2 instead, M=(r_plus^2+q^2)/(2*r_plus).
        mass=(4+x)/4
        r=mass+sqrt(mass**2-x)
        assert isclose(r,2)
        rows.append([x,ratio,mass,0])
    write('horizon.csv','q2_over_M2 fixed_mass_loss_over_leading fixed_area_mass_ratio fixed_area_loss',rows)


def counts():
    # Two independent oscillator towers, coefficients of prod (1-q^k)^-2.
    top=512
    p=[1]+[0]*top
    for _ in range(2):
        for k in range(1,top+1):
            for n in range(k,top+1):
                p[n]+=p[n-k]
    assert p[:6]==[1,2,5,10,20,36]
    cumulative=[]
    for n in p:
        cumulative.append(n+(cumulative[-1] if cumulative else 0))
    def number(E):
        return cumulative[int(E)] if E>=0 else 0
    rows=[]
    costs=[]
    D=12
    for u in (1,7):
        assert (u*u-1)%(2*D)==0
        a=D//gcd(D,u-1)
        b=D//gcd(D,u+1)
        gap=F(a*a,D)
        assert 2*a*b==D and gap*F(b*b,D)==F(1,4)
        for N in (1,8,32,128,512):
            for extra in (F(0),F(1,6),F(1,2)):
                E=N+extra
                neutral,unit=number(E),number(E-gap)
                loss=log2(neutral/unit)
                rows.append([u,str(gap),str(E),neutral,unit,loss])
        for beta in (log(3),2*pi):
            # Fixed electric sector. The additive offset cancels on normalizing.
            def entropy(offset):
                w=[p[k]*exp(-beta*(k+offset)) for k in range(top+1)]
                z=fsum(w)
                return -fsum((v/z)*log(v/z) for v in w if v)
            h0,h1=entropy(0),entropy(float(gap))
            assert abs(h0-h1)<1e-12
            weights=[exp(-beta*float(gap)*n*n) for n in range(-96,97)]
            rel=fsum(w*beta*float(gap)*(2*n+1) for n,w in
                     zip(range(-96,97),weights))/fsum(weights)
            assert isclose(rel,beta*float(gap))
            costs.append([u,beta,h0,h1,rel,rel/beta])
    write('count.csv','u gap budget neutral unit loss_bits',rows)
    write('entropy.csv','u beta S0_nats S1_nats shift_relative_nats shift_over_wave',costs)


def ordinary():
    # Radius of the modular ball is one. Normalize out 2 pi times
    # the Coulomb coefficient. Simpson quadrature of the field term.
    rows=[]
    for x in (.1,.2,.25,.5,.75,.9):
        n=4096
        h=(1-x)/n
        def weight(i):
            return 1 if i in (0,n) else 4 if i%2 else 2
        value=h/3*fsum(weight(i)*((x+h*i)**-2-1)/4 for i in range(n+1))
        expected=(1-x)**2/(4*x)
        assert isclose(value,expected,rel_tol=1e-10)
        rows.append([x,value,expected])
    write('ball.csv','inner_over_outer numerical_ratio analytic_ratio',rows)


if __name__=='__main__':
    OUT.mkdir(exist_ok=True,parents=True)
    horizon()
    counts()
    ordinary()
    print('Horizon, counts, modular entropy and ball controls passed')
