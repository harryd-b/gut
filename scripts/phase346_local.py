"""Exploratory test of the dilation root against a local shape change."""
import numpy as np
from phase346 import out, solve, modes, grams, ent, save


class Local:
    def __init__(self,base,eps):
        self.base,self.eps=base,eps

    def sol(self,y):
        d=y-np.log(.4)
        w=self.eps*np.exp(-.5*(d/.35)**2)
        F,u=self.base.sol(y-w)[:2]
        return np.array([F,u*(1+d*w/.35**2),0*F,0*F])


def run():
    base=solve(1.,2e-5,150.,1e-7)
    rows=[]
    for r in np.genfromtxt(out/'roots.csv',names=True,delimiter=','):
        n,R,b,h=int(r['cells']),r['outer'],r['b'],r['step']
        def value(t):
            s=Local(base,t)
            return sum(3*ent(*modes(s,0.,b,g,n,R))[0] for g in grams)
        slope=(value(h)-value(-h))/(2*h)
        rows.append([n,R,b,h,slope])
    save(out,'local','cells outer b step local_slope',rows)


if __name__=='__main__':
    run()
