"""Sample exact backgrounds and the Phase 284 growing radial direction."""
from phase284stability import *
import json
folder=previous.parent/'phase285'
if __name__=='__main__':
    folder.mkdir(exist_ok=True)
    _,y,z=hessian('B',60,3600,True,rate=.345076316,seed=True)
    z[:,1]/=np.sqrt(.75)
    z*=np.sign(z[np.argmax(abs(z[:,0])),0])/max(abs(z[:,0]))
    for n,kind in [(100,''),(160,''),(240,''),(100,'zoom'),(160,'zoom'),(240,'zoom'),(100,'long'),(160,'long')]:
        x=np.arange(1,(36 if kind=='long' else 12)*n+1)/n
        if kind=='zoom':
            from scipy.optimize import brentq
            x=np.array([brentq(lambda u:u+.35*(np.tanh((u-.36)/.044)+np.tanh(.36/.044))-s,0,s+1,xtol=1e-15) for s in x])
        r=x+6*(x-np.arctan(x))
        Y=np.log(r)
        mode=CubicSpline(y,z)(np.minimum(Y,y[-1]))
        data=[mode[:,0],mode[:,1]]
        for name in 'BA':
            F,u,V,h,N,A,hy=fields(load(name),np.minimum(Y,np.log(80)))
            F*=np.minimum(1,80/r)**2
            data.extend([F-np.pi,h/r**2])
        (folder/f'seed{n}{kind}.json').write_text(json.dumps([v.tolist() for v in data]+[x.tolist()]))
