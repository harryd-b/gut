"""Source and matching checks near the additional fourth-harmonic peak."""
from phase287 import *
from concurrent.futures import ProcessPoolExecutor
def one(job):
    f,d,opts=job
    return test(f,width=d,dr=.005,**opts)
if __name__=='__main__':
    jobs=[(f,d,opts) for f,d in [(.309,.4),(.308,.6),(.334,.4),(.34,.4)]
          for opts in [{},{'amp':.0025},{'amp':.00125},{'linear':True},{'R':72},{'H':7},{'far':2}]]
    with ProcessPoolExecutor(4) as pool:
        save('controls',list(pool.map(one,jobs)))
