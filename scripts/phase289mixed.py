"""Superposition tests. Fast displacement normalised to unit z at r=2."""
from phase289run import *
phases=(0,2,4,6)
settings=[(center,.005,.0000005),(center,.005,.0001),(23.5,.005,.0000005),(23.9,.005,.0000005)]
if __name__=='__main__':
    jobs=[(60,p,e,0,b,j) for p,a,b in settings for e in (0,a) for j in phases]
    with ThreadPoolExecutor(8) as pool:list(pool.map(evolve,jobs))
