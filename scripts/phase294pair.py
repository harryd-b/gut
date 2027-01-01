"""Exact phase envelope of two equal counter-travelling real waves."""
from phase293wave import evolve,base,np,ProcessPoolExecutor,out,csv,sys
from scipy.linalg import eigvalsh
dest=out.parent/'phase294'
def write(name,rows):
    with (dest/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def bilinear(C,u,p):
    d=C.shape[1]
    grad=np.empty(d,complex)
    grad[0]=u[0];grad[1:]=u[1:d]-u[:d-1]
    return .5*(C[0]@(p[:d]**2)+C[1]@(u[:d]**2)+C[2]@(grad**2))

class Pair:
    def __init__(self):
        self.data=[];self.work=self.flux=0j;self.events=[]
    def cross(self,t,C,u,p,d,E,energy,flux):
        self.events.append((t,energy/E,bilinear(C[:,:d],u,p)/E,flux/E,self.flux/E))
    def workstep(self,C,u,p,scale):
        self.work+=scale*bilinear(C,u,p)
    def record(self,t,C,u,p,d,E):
        self.data.append([bilinear(C[:,:d],u,p)/E,self.work/E,self.flux/E])

def matrix(a,c):
    return np.array([[a+c.real,-c.imag],[-c.imag,a-c.real]])
def trial(job):
    pair=Pair()
    info,rows=evolve(job,pair)
    e,w,f=np.array(pair.data).T
    err=max(abs(e-e[0]-w+f))
    assert err<1e-8
    E,W,F=np.array([[r[t] for r in rows] for t in ('energy','work','flux')])
    for key in ('finalSpin','phase','minOverlap','finalWork','finalFlux','lateWork','lateFlux'):
        info['travelling_'+key]=info.pop(key)
    info['pairJ']=0
    B=matrix(1,e[0])
    def extrema(a,c):return eigvalsh(matrix(a,c),B)
    def interval(i,j):
        return extrema(E[j]-E[i],e[j]-e[i])
    lo,hi=interval(0,-1)
    # Exact feasibility of positive gain in both halves via endpoints of positive arcs.
    arcs=[]
    for i,j in [(0,500),(500,1000)]:
        c=e[j]-e[i];a=E[j]-E[i]
        arcs.append((-np.angle(c),np.arccos(np.clip(-a/max(abs(c),1e-30),-1,1))))
    (a,x),(b,y)=arcs
    both=min(x,y)>0 and abs(np.angle(np.exp(1j*(a-b))))<x+y
    info.update(minGain=lo,maxGain=hi,both=bool(both),crossError=err,initialContrast=abs(e[0]),
                minFlux=extrema(F[-1],f[-1])[0],maxFlux=extrema(F[-1],f[-1])[1],
                minWork=extrema(W[-1],w[-1])[0],maxWork=extrema(W[-1],w[-1])[1])
    cycles=[]
    if len(pair.events)>1:
        _,a,c,_,_=pair.events[0]
        _,b,d,_,_=pair.events[-1]
        info.update(spanMin=extrema(b-a,d-c)[0],spanMax=extrema(b-a,d-c)[1])
    else:info.update(spanMin=None,spanMax=None)
    for (start,a,c,g,k),(end,b,d,h,l) in zip(pair.events,pair.events[1:]):
        if end-start<3:continue
        low,high=extrema(b-a,d-c)
        cycles.append(dict(**{key:info[key] for key in ['ell','seed','onlyZ','amp','n','h','dt','R']},
                           start=start,end=end,minGain=low,maxGain=high,minFlux=extrema(h-g,l-k)[0]))
    return info,cycles

def jobs():
    for l in (32,64):
        yield l,0,0,0,*base
        for i in range(4):
            for z in range(2):
                for a in [.0001,-.0001]:
                    yield l,i,z,a,*base
                    if l==64 and (i,z) in [(0,0),(3,1)]:
                        for args in [(120,.0125,.005,6),(80,.00625,.0025,10)]:yield l,i,z,a,*args
                    if l==64 and i>0 and z==0:
                        for dt in [.0025,.00125]:yield l,i,z,a,80,.0125,dt,6

if __name__=='__main__':
    with ProcessPoolExecutor(8) as pool:results=list(pool.map(trial,jobs()))
    write('pairs',[row for row,c in results])
    write('cycles',[y for row,c in results for y in c])
