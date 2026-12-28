"""Exploratory commensurability search. Input percentage points internally."""
from phase288pole import *
from scipy.optimize import newton
from concurrent.futures import ProcessPoolExecutor

def pair(p,h,R,g):
    low=find(p,1,h,R,{24:.33654,25:.38458,26:.41994}.get(p,.318)-.0007j,strength=g)
    high=find(p,1,h,R,.954-.017j,strength=g)
    return dict(s=p/100,kappa=g,dr=h,R=R,low=low['omega'],decayLow=low['gamma'],
                high=high['omega'],decayHigh=high['gamma'],detuning=3*low['omega']-high['omega'])
def crossing(options):
    h,R,g=options
    def fun(p):return pair(p,h,R,g)['detuning']
    start=23.71+(g-.19)*500
    p=newton(fun,start,x1=start+.03,tol=2e-6,maxiter=10)
    return pair(p,h,R,g)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:
        jobs=[(.01,48,k),(.005,48,k),(.0025,48,k),(.005,32,k),(.005,48,.1898),(.005,48,.1902)]
        answers=list(pool.map(crossing,jobs))
    write('crossings',answers)
    write('pairs',[pair(p,.0025,48,k) for p in (24,25,26)])
