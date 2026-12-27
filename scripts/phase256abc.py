import csv
from pathlib import Path
from itertools import product
from math import factorial
import numpy as np

out=Path(__file__).resolve().parents[1]/'data'/'phase256'


def save(name,header,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def exact(a):
    # The L=2 torus has two oriented links per neighbor pair.
    # Condition their sum of signed currents on their difference.
    prob=[a,8-2*a,a]
    w=np.convolve(prob,prob)
    moments=np.zeros(5)
    for x,y in product(range(-1,2),repeat=2):
        moments[x-y+2]+=prob[x+1]*prob[y+1]*(x+y)**2/4
    moments/=w
    edges=np.array(list(product(range(-2,3),repeat=4)))
    div=edges-np.roll(edges,1,axis=1)
    weight=np.prod(w[edges+2],axis=1)
    def layer(charges,sign):
        v=np.zeros(len(edges),dtype=np.int64)
        index={tuple(e):j for j,e in enumerate(edges)}
        for d,p in zip(div,weight):
            j=index.get(tuple(sign*(charges-d)))
            if j is not None: v[j]+=p
        return v.astype(object)
    def count(charges):return weight.astype(object)*layer(charges[:4],1)*layer(charges[4:],-1)
    ref=count(np.zeros(8,dtype=int))
    V=sum(ref)
    stiffness=(ref@moments[edges+2].sum(1))/V/2
    ratios=[sum(count(np.eye(8,dtype=int)[0]-np.eye(8,dtype=int)[i]))/V for i in (1,2,6)]
    return stiffness,ratios


def summary(x):
    return [np.mean(x),np.std(x,ddof=1)/np.sqrt(len(x))]


def run(extra=False):
    global out
    if extra: out=out/"extension"
    chains=24 if extra else 12
    vac=np.genfromtxt(out/'vacuum.csv',names=True,delimiter=',',dtype=int)
    visits=np.genfromtxt(out/'visits.csv',names=True,delimiter=',',dtype=int)
    assert not set(vac['seed'])&set(visits['seed'])
    vs=[];pairs=[];tests=[];raw=[]
    for L,a in product((2,8,12,16,24),(1,2)):
        if extra and (L<16 or a==1):continue
        v=vac[(vac['L']==L)&(vac['a']==a)]
        p=visits[(visits['L']==L)&(visits['a']==a)]
        def block(z):return z.reshape(chains,2,-1)
        hits=block(v['hits'])[:,:,0]
        wind=block(v['wind2'])[:,:,0]
        stiffness=wind.sum(1)/(3*L*hits.sum(1))
        mean,se=summary(stiffness)
        halves=(wind/(3*L*hits)).mean(0)
        beta=1/mean if mean else np.nan
        vs.append([L,a,a/4,mean,se,*halves,wind.sum(),beta,beta/(4*np.pi)])
        # Periodic Green function and symmetry orbit sizes on the same lattice.
        coords=np.indices((L,)*3)
        symbol=np.sum(4*np.sin(np.pi*coords/L)**2,axis=0)
        symbol[0,0,0]=np.inf
        G=np.fft.ifftn(1/symbol).real
        pos=np.sort(np.minimum(coords,L-coords).reshape(3,-1).T,axis=1)
        xyz,mult=np.unique(pos,axis=0,return_counts=True)
        dist=np.linalg.norm(xyz,axis=1)
        assert all(np.array_equal(block(p[k])[0,0],xyz[:,i]) for i,k in enumerate('xyz'))
        h=block(p['visits'])
        assert np.all(h.sum(2)==block(p['steps'])[:,:,0])
        assert np.all(h[:,:,0]==block(p['hits'])[:,:,0])
        single=h.sum(1)/mult
        C=single/single[:,0,None]
        green=G[tuple(xyz.T)]
        for i in range(len(xyz)):
            raw.append([L,a,*xyz[i],mult[i],dist[i],green[i],*summary(C[:,i])])
        if L==2:
            s0,c0=exact(a)
            for label,value,sm in zip(('flux','edge','face','body'),[s0,*c0],[stiffness,*C[:,1:].T]):
                val,err=summary(sm)
                tests.append([a,label,value,val,err,(val-value)/err])
                assert abs(val-value)<6*err
            continue
        for lo in (2,3,4):
            if lo==4 and L<16:continue
            keep=(dist>=lo)&(dist<=L/2)
            X=green[keep]
            weights=mult[keep]
            centered=X-np.average(X,weights=weights)
            coef=weights*centered/(weights@(centered**2))
            def fit(counts):
                y=counts[:,keep]
                if y.min()==0: return np.full(len(y),np.nan)
                return np.log(y)@coef
            slopes=fit(single)
            estimate,err=summary(slopes)
            split=[np.mean(fit(h[:,j]/mult)) for j in range(2)]
            ratio=mean*estimate if mean else np.nan
            ratioerr=np.hypot(estimate*se,err*mean) if mean else np.nan
            pairs.append([L,a,lo,beta,estimate,err,ratio,ratioerr,*split,int(h.sum(1)[:,keep].min())])
    save('vacuum_summary','L a bare v stderr first second sum_W2 beta coefficient',vs)
    save('fits','L a minimum predicted fitted stderr ratio ratio_stderr first second min_count',pairs)
    if not extra: save('validation','a test exact sample stderr z',tests)
    save('correlations','L a x y z multiplicity d G C stderr',raw)
    for row in tests+vs+pairs:print(*[round(float(x),6) if not isinstance(x,str) else x for x in row])


if __name__=='__main__':
    run()
    run(True)
