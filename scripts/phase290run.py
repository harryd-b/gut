"""Long box continuation of the phase-cycled initial data."""
from phase289seed import seed,previous,center
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from subprocess import run
folder=previous.parent/'phase290'
folder.mkdir(exist_ok=True)
groups=[(60,p) for p in (23.75,center,23.6,23.8,23.73,23.77,23.9)]+[(100,23.75)]
def prepare(job):
    n,p=job
    seed(p,folder,43,[n])
def evolve(job):
    n,p,i=job
    run(['node','scripts/phase285.cjs',str(n),'.005','460','0','1','farField',str(p),str(i),'0','0'],check=True)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:list(pool.map(prepare,groups))
    with ThreadPoolExecutor(10) as pool:list(pool.map(evolve,[(n,p,i) for n,p in [groups[0],groups[-1],*groups[1:-1]] for i in range(8)]))
