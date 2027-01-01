"""Real initial data from the four complex radial poles."""
from phase288pole import find,background,fields,previous,np,json,k,rad
from scipy.interpolate import CubicSpline
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from subprocess import run
import csv
folder=previous.parent/'phase291'
folder.mkdir(exist_ok=True)
target=23.75
names=['slow','fast','upper1','upper2']
radii=[.125,.25,.375,.5,.75,1,1.5,2,3,4,6,8,12,16,24,32,48,64]
def write(name,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)

def mode(p,g,i,h,R):
    guess=[.385-.001j if p==25 else .318+.065*(p-23.7023)-.0006j,
           .955-.017j,.987-.0012j,.9944-.00035j][i]
    x,Y,o=find(p,1,h,R,guess,vector=True,strength=g)
    Y/=x[:,None]
    Y[:,1]/=np.sqrt(1-p/100)
    core=Y[x<=12]
    Y/=core.flat[np.argmax(abs(core))]
    return x,Y,o

def prepare(i):
    return mode(target,k,i,.005,72)
def seed():
    with ProcessPoolExecutor(4) as pool:data=list(pool.map(prepare,range(4)))
    for n in [80,120]:
        x=np.arange(1,22*n+1)/n
        r=x+6*(x-np.arctan(x))
        F,u,V,h,N,A,hy=fields(background(target),np.log(np.minimum(r,80)))
        F*=np.minimum(1,80/r)**2
        d=dict(grid=x.tolist(),F=(F-np.pi).tolist(),Z=(h/r**2).tolist(),modes=[],
               indices=[int(np.searchsorted(r,R,side='right')) for R in radii])
        taper=(1+np.cos(np.pi*np.clip((r-52)/18,0,1)))/2
        for X,Y,o in data:
            y=CubicSpline(X,Y)(np.minimum(r,72))*taper[:,None]
            d['modes'].append(np.column_stack([y,-1j*o*y/(A*N)[:,None]]).real.T.tolist())
        (folder/f'seed{n}_{target}.json').write_text(json.dumps(d))

jobs=[(n,i,only,a) for n,a in [(80,.0001),(120,.0001),(80,.00005)]
      for i in range(4) for only in (0,1)]
def evolve(job):
    n,i,only,a,sign=job
    run(['node','scripts/phase285.cjs',str(n),str(sign*a),'100','0','1','clock',str(target),str(i),str(only),'0'],check=True)
if __name__=='__main__':
    seed()
    with ThreadPoolExecutor(8) as pool:list(pool.map(evolve,[(*j,sign) for j in jobs for sign in (-1,1)]))
