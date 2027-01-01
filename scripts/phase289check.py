"""Separate initial phase order from temporal frequency. Use signed, not absolute, power."""
from phase289mixed import *
from phase289extra import more
from phase289seed import np,json
import csv,gzip
from functools import lru_cache

def save(name,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)

def read(n,p,a,i,b=0,j=0):
    name='_'.join('5e-7' if v==5e-7 else f'{v:.10f}'.rstrip('0').rstrip('.') for v in [n,p,a,i,b,j])
    y=np.frombuffer(gzip.decompress((folder/(name+'.f64.gz')).read_bytes()),dtype='<f8').reshape(-1,25)
    assert len(y)==1001 and np.isfinite(y).all()
    drift=max(abs(y[:,1]/y[0,1]-1))
    assert drift<1e-5
    budgets[name]=dict(run=name,drift=drift,minN=min(y[:,2]))
    return y
budgets={}
@lru_cache(None)
def modes(n,p):
    d=json.loads((folder/f'seed{n}_{p}.json').read_text())
    x=np.array(d['grid']);r=x+6*(x-np.arctan(x))
    indices=[np.where(r<=j)[0][-1] for j in [.5,1,2,4,8,16]]
    def vec(m):
        return (np.array(m['real'])+1j*np.array(m['imag']))[:2,indices].T.flatten()
    return d['low']['freq'],d['high']['freq'],d['high']['decay'],vec(d['low']),vec(d['high'])

t=np.arange(1001)/5
def avg(x,start=120,stop=200):
    mask=(t>=start)&(t<=stop)
    return np.average(x[mask],axis=0,weights=np.hanning(sum(mask)))
def transfer(n,p,a):
    low,high,g,L,H=modes(n,p)
    raw=np.stack([read(n,p,a,i) for i in range(8)])
    orders=np.fft.fft(raw,axis=0)/4
    first=orders[1,:,5]/L[0]
    third=orders[3]
    # Remove the actual slow phase. In the linear solution it decreases at omega_low.
    locked=third*np.exp(-3j*np.angle(first))[:,None]
    S=avg(locked)
    gammaL=json.loads((folder/f'seed{n}_{p}.json').read_text())['low']['decay']
    delta=3*(-np.polyfit(t,np.unwrap(np.angle(first)),1)[0])-high
    rate=3*gammaL-g+1j*delta
    kernel=avg(abs(first)**3*np.expm1(rate*t)/rate)/avg(abs(first)**3)
    profile=S[[6,8,10,12]]
    mode=H[[1,3,5,7]]
    corr=abs(np.vdot(mode,profile))/(np.linalg.norm(mode)*np.linalg.norm(profile))
    result=dict(n=n,s=p/100,a=a,low=low,high=high,gamma=g,detuning=3*low-high,
                slow=avg(abs(first)),omegaFit=-np.polyfit(t,np.unwrap(np.angle(first)),1)[0],
                response=abs(S[10]),scaled=abs(S[10])/a**3,
                measured=abs(S[10])/avg(abs(first)**3),phase=np.angle(S[10]),
                spatial=corr,leak=abs(third[0,10]),early=abs(avg(locked,60,140)[10])/a**3,
                kernelReal=kernel.real,kernelImag=kernel.imag)
    for r,j in [(8,15),(16,21)]:
        for label,l in [('F',j),('Z',j+2)]:
            result[f'{label}{r}']=.5*(S[l]*S[l+1].conjugate()).real
        for start,end in [(40,120),(60,140),(80,160),(100,180),(120,200),(140,200)]:
            window=avg(locked,start,end)
            power=.5*(window[j]*window[j+1].conjugate()).real
            broad=avg(.5*(third[:,j]*third[:,j+1].conjugate()).real,start,end)
            windows.append(dict(n=n,s=p/100,a=a,r=r,start=start,end=end,
                                coherentF=power,phaseOrderF=broad,local=abs(window[10])/a**3))
    for target in [20,40,60,80,100,120,140,160,180]:
        value=avg(locked,target-20,target+20)[10]
        times.append(dict(n=n,s=p/100,a=a,t=target,scaled=abs(value)/a**3,phase=np.angle(value)))
    return result

def project(y,low,mid,span=60):
    # Local regression of real fields against harmonics plus slowly varying envelopes.
    mask=abs(t-mid)<=span/2
    z=(t[mask]-mid)/(span/2)
    B=[np.ones(len(z))]
    for j in range(1,6):B.extend([np.cos(j*low*t[mask]),np.sin(j*low*t[mask])])
    B=np.array(B).T
    design=np.hstack([B*z[:,None]**k for k in range(4)])
    weight=np.hanning(len(z))[:,None]
    coef=np.linalg.lstsq(weight*design,weight*y[mask],rcond=None)[0]
    return coef[1]+1j*coef[2],coef[5]+1j*coef[6]

def compare(p,a,b):
    low,high,g,L,H=modes(60,p)
    slow=read(60,p,a,0)[:,[5,10]]
    for j in phases:
        mix=read(60,p,a,0,b,j)[:,[5,10]]
        fast=read(60,p,0,0,b,j)[:,[5,10]]
        for span in (60,80):
            for mid in range(span//2,201-span//2,10):
                u,v=project(mix,low,mid,span)
                x,y=project(slow,low,mid,span)
                f,h=project(fast,low,mid,span)
                angle=lambda z,r:np.angle(z[1]/(r[0]/L[0])**3)
                yield dict(s=p/100,a=a,b=b,phaseIndex=j,span=span,t=mid,mixed=abs(v[1]),
                    separate=abs(y[1]+h[1]),slowThird=abs(y[1]),fastOnly=abs(h[1]),
                    residual=abs(v[1]-y[1]-h[1]),relative=abs(v[1]-y[1]-h[1])/(abs(y[1])+abs(h[1])),
                    slowResidual=abs(u[0]-x[0]-f[0])/abs(x[0]),phase=angle(v,u),nullPhase=angle(y+h,x+f))

if __name__=='__main__':
    times=[];windows=[]
    rows=[transfer(*group) for group in groups+more]
    save('transfer',rows);save('times',times);save('windows',windows)
    for row in rows:print(*[float('%.5g'%row[k]) for k in ('n','s','a','detuning','scaled','measured','phase','spatial','F8','F16','Z8','Z16')])
    comparisons=[z for job in settings for z in compare(*job)]
    save('mixed',comparisons)
    save('budgets',list(budgets.values()))
    print('runs',len(budgets),'drift',max(b['drift'] for b in budgets.values()))
    for p,a,b in settings:
        d=[x for x in comparisons if x['s']==p/100 and x['b']==b and x['span']==60]
        print(p,b,'median residual',np.median([x['relative'] for x in d]))
        for mid in (30,90,170):
            z=[x for x in d if x['t']==mid]
            print(mid,*[round(abs(np.mean(np.exp(1j*np.array([x[key] for x in z])))),4) for key in ['phase','nullPhase']])
