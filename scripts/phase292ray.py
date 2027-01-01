"""Trace null rays on sampled live metrics, subtracting unperturbed grid bias."""
from phase291rings import metric
from phase291seed import folder,target,names,k,np,json,csv,run,ThreadPoolExecutor,CubicSpline,seed
from scipy.interpolate import RectBivariateSpline
from scipy.integrate import solve_ivp
import gzip

out=folder.parent/'phase292'
def save(file,rows):
    with (out/(file+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader();w.writerows(rows)

def launch(job):
    n,i,z,a=job
    run(['node','scripts/phase285.cjs',str(n),str(a),'18','0','1','dense',str(target),str(i),str(z),'0'],check=True)

def read(n,i,z,a):
    file=out/f'{n}_{target}_{np.format_float_positional(a,trim="-")}_{i}_{z}_0.f64.gz'
    data=np.frombuffer(gzip.decompress(file.read_bytes()),dtype='<f8').reshape(361,-1)
    assert np.isfinite(data).all() and data[-1,0]==18
    return data[:,4:].reshape(361,-1,4)[:,:,:2]

def trace(r,delta,stride=1):
    t=np.arange(361)*.05
    live=[RectBivariateSpline(t[::stride],r,d[::stride]) for d in delta.transpose(2,0,1)]
    x=np.linspace(.25,.85,4001)
    q,b,_=metric(x,target,k)
    base=CubicSpline(x,np.array([x*q,b]).T)
    def rates(t,y):
        r,p,phi=y
        assert .28<r<.82 and t<=18
        nu,b=base(r)+[f.ev(t,r) for f in live]
        nr,br=base(r,1)+[f.ev(t,r,dy=1) for f in live]
        q=nu/r
        H=np.hypot(b*p,q)
        return [b*b*p/H,-(b*br*p*p+q*(nr-q)/r)/H,q*q/H]
    def finish(t,y):return y[2]-4*np.pi
    finish.terminal=True
    ans=solve_ivp(rates,(0,18),[.4139391003775232,0,0],events=finish,
                  method='DOP853',rtol=2e-11,atol=2e-13,max_step=.08)
    assert ans.status==1
    return np.array([ans.t[-1],*ans.y[:2,-1]])

if __name__=='__main__':
    grids={}
    if not all((folder/f'seed{n}_{target}.json').exists() for n in (80,120)):seed()
    jobs=[]
    for n in (80,120):
        d=json.loads((folder/f'seed{n}_{target}.json').read_text())
        x=np.array(d['grid']);r=x+6*(x-np.arctan(x))
        idx=np.where((r>.20)&(r<1))[0]
        d['indices']=(idx+1).tolist()
        grids[n]=r[idx]
        (out/f'seed{n}_{target}.json').write_text(json.dumps(d))
        jobs.append((n,0,0,0))
        jobs.extend((n,i,z,a*sign) for i in range(4) for z in range(2)
                    for a in ([.0001,.00005] if n==80 else [.0001]) for sign in (-1,1))
    with ThreadPoolExecutor(6) as pool:list(pool.map(launch,jobs))
    rows=[]
    for n,r in grids.items():
        ref=read(n,0,0,0)
        base=trace(r,ref-ref)
        print('control',base,flush=True)
        assert np.max(abs(base-[17.022104008,.4139391003775232,0]))<1e-6
        for m,i,z,a in jobs:
            if m!=n or a<=0:continue
            for stride in ([1,2] if n==120 else [1]):
                plus,minus=[trace(r,read(n,i,z,sign*a)-ref,stride) for sign in (1,-1)]
                dt,dr,dp=(plus-minus)/2
                rows.append(dict(n=n,mode=names[i],onlyZ=z,amp=a,sampling=.05*stride,
                                 oddTime=dt,oddRadius=dr,oddMomentum=dp,evenTime=(plus+minus)[0]/2-base[0],
                                 tPlus=plus[0],rPlus=plus[1],pPlus=plus[2],tMinus=minus[0],rMinus=minus[1],pMinus=minus[2]))
    save('ray',rows)
