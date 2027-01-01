"""Capacity controls. All entropies in nats. The area budget is hypothetical."""
import numpy as np
from phase276base import read,save
a=read('thermal')
b=read('thermalInfo')
rows=[];swap=[]
def info(p):
    z=p.sum(1)[:,None]*p.sum(0)[None,:]
    return np.sum(p*np.log(p/z))
def logodds(p):
    return -.25*np.log(p[0,0]*p[1,1]/(p[0,1]*p[1,0]))
for r,t in zip(a,b):
    keys=['L','step','g','end','beta']
    key=[r[k] for k in keys]
    assert key==[t[k] for k in keys]
    # Source labels +/-. Multiplying the canonical state by a positive
    # block constant leaves every normalised conditional state unchanged.
    z=r['sectorRate']
    p=np.exp(-z*np.array([[1,-1],[-1,1]]))
    p/=p.sum()
    q=p[:,::-1]
    assert abs(info(p)-info(q))<1e-12
    assert abs(logodds(p)-z)<1e-12 and abs(logodds(q)+z)<1e-12
    other=(r['equalMassRate']+logodds(q))*r['modularTime']
    swap.append([*key,info(p),info(q),z,logodds(q),r['phase'],other])
    for n in [12,24,48]:
        # Assume N area units and N/4 nats. All fit nine endpoint records.
        assert n/4>=np.log(9)
        rows.append([*key,n,n/4,t['information'],4*t['information']/n,
                     t['capacityFraction'],r['phase']])
save('capacity','L,step,g,end,beta,areaUnits,budget,information,areaFraction,recordFraction,phase',rows)
save('swap','L,step,g,end,beta,originalInfo,swappedInfo,originalOdds,swappedOdds,phase,swappedPhase',swap)
assert np.max(abs(a['phase']-a['odd']*a['t20']))<1e-12
assert np.max(abs(a['canonicalRate']-a['sectorRate']-a['equalMassRate']))<1e-12
assert np.max(abs(a['phase'][a['step']==0]))<1e-11
print(swap[1])
