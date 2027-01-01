"""Continue both backgrounds and recompute each unstable direction."""
from phase284stability import *
from types import SimpleNamespace
from scipy.optimize import brentq
import json
folder=previous.parent/'phase286'
folder.mkdir(exist_ok=True)
def prepare(percent):
    s=percent/100
    pairs=[]
    for label in 'BA':
        obj=SimpleNamespace(sol=load(label))
        for value in np.linspace(.25,s,6)[1:]:
            obj=step(value,k,5e-5,80,2e-8,obj)
        pairs.append(obj)
    B,A=pairs
    cases['B']=s
    def low(g):return hessian('B',60,1200,True,B.sol,k,rate=g)
    rate=brentq(low,0,1)
    _,y,z=hessian('B',60,3600,True,B.sol,k,rate=rate,seed=True)
    z[:,1]/=np.sqrt(1-s)
    z*=np.sign(z[np.argmax(abs(z[:,0])),0])/max(abs(z[:,0]))
    rows=[record(s,k,5e-5,80,obj) for obj in pairs]
    assert rows[0]['center']<rows[1]['center']
    gap=(rows[0]['massRatio']-rows[1]['massRatio'])*8*np.pi
    print(s,rate,gap,flush=True)
    (folder/f'roots{percent}.json').write_text(json.dumps(dict(B=rows[0],A=rows[1],rate=rate,gap=gap),indent=2)+'\n')
    for n in (100,160):
        x=np.arange(1,36*n+1)/n
        r=x+6*(x-np.arctan(x))
        Y=np.log(r)
        mode=CubicSpline(y,z)(np.minimum(Y,y[-1]))
        data=[mode[:,0],mode[:,1]]
        for obj in pairs:
            F,u,V,h,N,A,hy=fields(obj.sol,np.minimum(Y,np.log(80)))
            F*=np.minimum(1,80/r)**2
            data.extend([F-np.pi,h/r**2])
        (folder/f'seed{n}_{percent}.json').write_text(json.dumps([v.tolist() for v in data]+[x.tolist()]))
if __name__=='__main__':
    for s in [24,26]:prepare(s)
