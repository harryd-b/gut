"""Exact integer tests on paired Phase 117 charge sectors."""
import csv
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys


def save(out,name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def graph(D,u):
    return {(i,u*i%D) for i in range(D)}


def shifts(D,u):
    # T acts on signed integer sites, not on charges modulo winding.
    valid = lambda x,y: (y-u*x)%D == 0
    a = next(i for i in range(1,D+1) if valid(i,i))
    b = next(i for i in range(1,D+1) if valid(i,-i))
    assert 2*a*b==D and gcd(a,b)==1
    for x in range(-D,D+1):
        for y in range(-D,D+1):
            inside = (x+y)%(2*a)==0 and (x-y)%(2*b)==0
            assert inside==valid(x,y)
            if inside:
                n,m = (x+y)//(2*a),(x-y)//(2*b)
                assert (x,y)==(a*n+b*m,a*n-b*m)
                assert F(x*x-y*y,2*D)==n*m
                assert F(x*x+y*y,2*D)==F(a*n*n,2*b)+F(b*m*m,2*a)
                assert valid(-x,-y) and valid(y,x)
                assert valid(x+D,y) and valid(x,y+D)
                assert not valid(x+1,y)
    assert (a*b+b*a,a*b-b*a)==(D,0)
    assert (a*b-b*a,a*b+b*a)==(0,D)
    return a,b


def run(out):
    out.mkdir(exist_ok=True,parents=True)
    audits,models,crossings = [],[],[]
    with (Path(__file__).resolve().parents[1]/'data/phase133.csv').open() as f:
        prior = {}
        for row in csv.DictReader(f):
            key = row['word']
            pair = int(row['K']),row['length']
            assert prior.setdefault(key,pair)==pair
    for D in range(2,25,2):
        pairs = set()
        for u in range(D):
            if gcd(u,D)!=1:
                continue
            G = graph(D,u)
            mutual = all((i*j-r*s)%D==0 for i,r in G for j,s in G)
            spin = all((i*i-r*r)%(2*D)==0 for i,r in G)
            assert mutual==((u*u-1)%D==0)
            assert spin==((u*u-1)%(2*D)==0)
            audits.append([D,u,int(mutual),int(spin)])
            if not spin:
                continue
            a,b = shifts(D,u)
            pairs.add((a,b))
            E,M = F(a*a,D),F(b*b,D)
            assert E*M==F(1,4)
            models.append([D,u,a,b,E,M,F(a,D),F(b,D),int(E==M)])
            for label,(K,length) in prior.items():
                # Single chiral component, E7 in units of 2 pi.
                mixed = F(K*a*b,D)
                assert mixed==F(K,2)
                crossings.append([D,u,label,K,mixed,K*E,K*M,length,E,M])
        expected = {(a,D//(2*a)) for a in range(1,D//2+1)
                    if D%(2*a)==0 and gcd(a,D//(2*a))==1}
        assert pairs==expected
    save(out,'audit','D u mutual spin',audits)
    save(out,'models','D u a b E M E_winding M_winding self_dual',models)
    save(out,'crossings','D u word K EM EE MM length E1_e_per_length E1_m_per_length',crossings)
    print(len(audits),len(models),len(prior),len(crossings))


if __name__=='__main__':
    run(Path(sys.argv[1]))
