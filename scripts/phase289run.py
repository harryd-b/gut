from phase289seed import folder,center,shares
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
import sys
groups=[(60,center,.005),(60,center,.01),(60,center,.0025)]+[(60,p,.005) for p in shares if p!=center]+[(100,center,.005)]
def evolve(args):
    n,p,a,i,b,j=args
    run(['node','scripts/phase285.cjs',str(n),str(a),'200','0','1','cycle',str(p),str(i),str(b),str(j)],check=True)
if __name__=='__main__':
    jobs=[(n,p,a,i,0,0) for n,p,a in groups for i in range(8)]
    with ThreadPoolExecutor(8) as pool:list(pool.map(evolve,jobs))
