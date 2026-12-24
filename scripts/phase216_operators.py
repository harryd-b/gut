"""Compare the deck action and a compact electric translation without wrapping sites."""
import csv
from fractions import Fraction as Q
from pathlib import Path
import sys
import numpy as np
from phase161 import save
from phase216 import L


def run(out):
    with (out/'transport.csv').open() as f:
        histories = [row for row in csv.DictReader(f) if row['grid']=='64']
    with (Path(__file__).resolve().parents[1]/'data/phase215/models.csv').open() as f:
        models = list(csv.DictReader(f))
    # Use actual integrated section values in the Maxwell control.
    maxwell = []
    for row in histories:
        W = float(row['integral'])
        for g in (.5,1.,2.):
            E = -g*W/L**2
            energy = L**3*E**2/2
            ratio = energy/(2*np.pi/L)
            exact = g*g/(4*np.pi)*float(row['expected'])**2
            assert abs(ratio-exact)<.00001
            maxwell.append([row['path'],row['cut'],g,E,energy,ratio,exact])
    save(out,'maxwell','path cut g uniform_E energy ratio exact',maxwell)

    # On full integer labels, T shifts a site and Z adds r/D turns.
    # Compare two orderings at the same incoming sector. No finite
    # cyclic truncation of the spectrum is used.
    deck,assignments = [],[]
    for model in models:
        D,u,a,b = (int(model[k]) for k in ('D','u','a','b'))
        for W in (-1,0,1,2,D):
            for n in (-1,0,1):
                start = (a*n,a*n)
                # Give the moving carrier a left deck offset W*a.
                for order in ('after','before'):
                    r,s = start
                    turns = Q(0)
                    ops = [('shift',a),('deck',W*a)] if order=='after' else [
                        ('deck',W*a),('shift',a)]
                    for op,p in ops+[('shift',-a)]:
                        if op=='shift':
                            r,s = r+p,s+p
                        else:
                            turns += Q(p*r,D)
                        assert (s-u*r)%D==0
                    assert (r,s)==start
                    assert turns==Q(W*a*a*(n+int(order=='after')),D)
                    deck.append([D,u,W,n,order,str(turns%1),r-start[0],s-start[1]])
            # Conditional identification with a compact flux shift.
            # Assume one pump moves one primitive flux, with either
            # orientation chosen consistently. Test gauge covariance.
            dr = a*W
            assert (dr-u*dr)%D==0
            gap = Q(2*dr**2,2*D)
            assert gap==W*W*Q(model['E'])
            theta = np.linspace(0,2*np.pi,257)
            chi = np.exp(1j*W*theta)
            assert abs(chi[0]-chi[-1])<1e-12
            assert abs(np.mean(chi[:-1])-int(W==0))<1e-12
            # Compare two initial fluxes including a nonzero magnetic site.
            for n,m in ((0,0),(-1,2)):
                r,s = a*n+b*m,a*n-b*m
                n1 = Q(r+dr+s+dr,2*a)
                assert n1-n==W and Q(r-s,2*b)==m
                assert Q((r+dr)**2+(s+dr)**2-r*r-s*s,2*D)==Q(model['E'])*(2*n*W+W*W)
            assignments.append([D,u,W,dr,dr,str(gap)])
    save(out,'deck','D u W incoming order turns_mod_one delta_left delta_right',deck)
    save(out,'shifts','D u W delta_left delta_right gap_from_vacuum',assignments)
    print(len(maxwell),len(deck),len(assignments))


if __name__=='__main__':
    run(Path(sys.argv[1]))
