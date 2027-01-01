"""Conditional smooth displacement controls. Run dev before fresh."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.special import expit, roots_legendre
from phase145_detector import bump,line
from phase145_fields import setup,shapes,sites

PROBES=[(0,.25),(.5,.5),(-.375,.75)]
CENTRES=np.array([0.,-.35,.35,1.6])
W=.075


def ramp(z):
    inside=abs(z)<1
    t=np.where(inside,z,0.)
    d=1-t*t
    s=2*t/d
    return (np.where(inside,expit(s),z>=1),
            np.where(inside,expit(s)*expit(-s)*2*(1+t*t)/(d*d*W),0.))


def measure(c,a,n):
    x,w=roots_legendre(n)
    edges=np.unique(np.r_[c-a,c+a,CENTRES-W,CENTRES+W])
    half=np.diff(edges)[:,None]/2
    u=(edges[:-1,None]+half*(1+x)).ravel()
    weight=(half*w).ravel()
    h,q=ramp((u[:,None]-CENTRES)/W)
    p,dp=bump(u-c,a)
    assert np.max(abs(weight@q-1))<1e-10
    return (weight*p)@q,-(weight*dp)@h,line(a,a,0,n)[0].real


def detectors(tag,out):
    base={}
    with (out/(tag+'_probes.csv')).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('probe n skew direct parts variance gap step passed'.split())
        for i in ([0,1] if tag=='dev' else [2]):
            last=None
            for n in (64,128,256,512,1024):
                d,b,v=measure(*PROBES[i],n)
                current=[]
                passed=True
                for j,s in enumerate((-1,0,1,'off','minus')):
                    k=0 if isinstance(s,str) else s
                    weights=np.array([.5,.25-.125*k,.25+.125*k,-1.])
                    weights*=0 if s=='off' else -1 if s=='minus' else 1
                    m,p=weights@d,weights@b
                    a=np.array([m,p,v])
                    current.append(a)
                    gap=abs(m-p)/max(1,abs(m))
                    step=max(abs(a-last[j])/np.maximum(1,abs(a))) if last is not None else None
                    ok=step is not None and gap<1e-7 and step<1e-8
                    writer.writerow([i,n,s,m,p,v,gap,step,int(ok)])
                    passed &= ok
                last=current
                if passed and n>=256:
                    break
            assert passed
            intercept=current[1][0]
            slope=current[2][0]-intercept
            assert abs(intercept+current[4][0])<1e-12 and current[3][0]==0
            assert abs(current[0][0]-intercept+slope)<1e-12
            assert (abs(slope)<1e-12 if i==0 else slope>0 if i==1 else slope<0)
            base[i]=(intercept,slope,v)
            print(i,base[i],'contrast per independent pair',2*abs(slope)/np.sqrt(2*v))
    return base


def fields(cache,name,d):
    ref=None
    for depth in (5,6,7):
        a,y=setup(cache,name,d,depth,ref)
        if ref is None:
            ref=y
        e=np.eye(7)
        coeff=np.array([*e,*[(e[i]+e[j])/np.sqrt(2) for i in range(4) for j in range(4,7)]]).T
        point=a.observe(np.array([.13+.07j]),np.exp(.4j),0)[0]@coeff
        reverse=a.observe(np.array([.13+.07j]),-np.exp(.4j),0)[0]@coeff
        assert np.max(abs(point+reverse))<1e-12
        for level,ang in [(3,64),(4,32),(4,64)]:
            x,w=sites(d,level)
            g=a.sample(x)@coeff
            u=np.exp(-2j*np.pi*np.arange(ang)/ang)
            z=np.tanh((g[:,None,:]*u[None,:,None]).real)
            mean=w@z.mean(axis=1)
            assert max(abs(mean))<1e-12
            yield depth,len(x),ang,np.tanh(point),mean,w@(z*z).mean(axis=1)


def run(tag,cache,out):
    assert tag in ('dev','fresh')
    out.mkdir(exist_ok=True,parents=True)
    base=detectors(tag,out)
    if tag=='fresh':
        with (out/'dev_probes.csv').open() as f:
            data=list(csv.DictReader(f))
        for i in (0,1):
            t={r['skew']:r for r in data if int(r['probe'])==i}
            a=float(t['0']['direct'])
            base[i]=(a,float(t['1']['direct'])-a,float(t['0']['variance']))
    with (out/(tag+'_fields.csv')).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('shape depth sites angles field probe skew marked reverse uniform excess_variance on_off_sd'.split())
        for name,d in shapes():
            if name not in ('O','A+20','B-20') or (tag=='dev' and name=='B-20'):
                continue
            for depth,l,n,z,m,q in fields(cache,name,d):
                for i,(a,b,v) in base.items():
                    if tag=='fresh' and name!='B-20' and i!=2:
                        continue
                    for j,k in enumerate(z):
                        excess=b*b*(q[j]-m[j]**2)
                        writer.writerow([name,depth,l,n,j,i,k,a+b*k,a-b*k,a+b*m[j],excess,np.sqrt(2*v+excess)])
            print(name,'complete',flush=True)


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
