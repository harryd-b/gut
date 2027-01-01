"""Adaptive follow-up: resolve the peak and phase-cycle the mixed response."""
from phase289mixed import *
from phase289seed import seed
from concurrent.futures import ProcessPoolExecutor
extra=[23.65,23.73,23.75,23.77,23.85]
more=[(60,p,.005) for p in extra]+[(100,23.75,.005)]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:list(pool.map(seed,extra))
    jobs=[(n,p,a,i,0,0) for n,p,a in more for i in range(8)]
    for b in (5e-7,.0001):
        jobs.extend((60,center,.005,i,b,(3*i+j)%8) for j in phases for i in range(1,8))
        jobs.extend((60,center,0,0,b,j) for j in (1,3,5,7))
    with ThreadPoolExecutor(8) as pool:list(pool.map(evolve,jobs))
