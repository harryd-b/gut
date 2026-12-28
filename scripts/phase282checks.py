"""Modular oscillator control, mass sum rule and independent boundary profiles."""
from phase282core import *
import numpy as np
def data(name):
    return np.genfromtxt(root/(name+'.csv'),names=True,delimiter=',')
def modular():
    rows=[]
    for k in [.25,1.,2.]:
        w=np.array([k,np.sqrt(1+k*k)])
        for beta in [.5,1.,2.]:
            n=1/np.expm1(beta*w)
            entropy=np.sum((1+n)*np.log1p(n)-n*np.log(n))
            for s in [.25,.5,.75,1.]:
                weights=np.array([s,1-s])
                var=(n+.5)/w
                # Integral of the Euclidean thermal correlator.
                tau=np.linspace(0,beta,1001)[:,None]
                corr=(((1+n)*np.exp(-tau*w)+n*np.exp(tau*w))/(2*w))@weights
                chi=simpson(corr,x=tau[:,0])
                inferred=(chi-1/w[1]**2)/(1/w[0]**2-1/w[1]**2)
                assert abs(inferred-s)<1e-9
                rows.append(dict(k=k,beta=beta,s=s,gap0=beta*w[0],gap1=beta*w[1],
                    entropy=entropy,variance=weights@var,chi=chi,inferred=inferred,
                    shortSum=sum(weights),condition=1/(1/w[0]**2-1/w[1]**2)))
    save('modular',rows)
if __name__=='__main__':
    modular()
    c=data('cores')
    rows=[]
    for t in c[c['outer']==80]:
        s=t['s']
        # Perturb the coupling share, re-solving the whole core with cold starts.
        def mass(x):
            sol=solve(x,5e-5,80,2e-8)
            return assess(sol,x,5e-5,80)[0]['massRatio']
        h=.001
        slope=(t['coulomb']-t['screened'])/(8*np.pi)
        a=mass(s-h)
        r=(mass(s+h)-a)/(2*h) if s<1 else (3*t['massRatio']-4*a+mass(1-2*h))/(2*h)
        assert abs(slope-r)<1e-6 and slope>0
        floor=3*np.sqrt(s)/8
        shape=(2*t['gradient']/3-5*(s*t['coulomb']+(1-s)*t['screened'])/24)/(8*np.pi)
        assert t['massRatio']<floor and shape>0 and t['boundFine']>0
        rows.append(dict(s=s,predictedSlope=slope,measuredSlope=r,mass=t['massRatio'],fragmentFloor=floor,
                         affineFloor=shape,radialMeshChange=abs(t['boundFine']-t['boundCoarse'])))
    save('selection',rows)
    for filename,keys in [('cores',['bvp','virial','fieldError']),('space',['residual0','residual1','predictionError','reciprocity0','reciprocity1']),('gravity',['residual','integralError'])]:
        print(filename,[(k,float(max(abs(data(filename)[k])))) for k in keys])
