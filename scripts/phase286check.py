"""Signed flux budgets and energy cross spectra. All times are at infinity."""
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.signal import find_peaks, correlate
import gzip,json,csv
root=Path(__file__).resolve().parents[1]/'data'/'phase286'
dt=.05
def save(name,rows):
    with (root/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

def spectrum(t,v,g):
    # Subtract weighted DC before tapering. Preserve signed covariance exactly.
    h=np.hanning(len(t))
    def centre(x):return h*(x-np.average(x,weights=h*h))
    a,b=centre(v),centre(g)
    size=8*len(t)
    spec=(np.fft.rfft(a,size)*np.conj(np.fft.rfft(b,size))).real
    spec[1:-1]*=2
    spec/=size*(h@h)
    err=abs(spec.sum()-a@b/(h@h))/max(abs(spec).sum(),1e-40)
    assert err<1e-10
    return np.fft.rfftfreq(size,dt)*2*np.pi,spec,err

def load(file):
    d=np.genfromtxt(file,names=True,delimiter=',').view(np.recarray)
    z=np.frombuffer(gzip.decompress(file.with_suffix('.f64.gz').read_bytes()),dtype='<f8')
    return d,z.reshape(len(d),5,6)

def analyse(file):
    d,z=load(file)
    name=file.stem
    n=int(name.split('_')[0])
    share=int(name[-2:])
    assert d.t[-1]==400 and np.max(np.abs(np.diff(d.t)-dt))<1e-10
    if share==25:
        gap=(.12573136459420708-.12564382599332813)*8*np.pi
        old=root.parent/'phase285'/(name[:-2]+'.csv')
        if old.exists():assert old.read_bytes()==file.read_bytes()
    else:gap=json.loads((root/f'roots{share}.json').read_text())['gap']
    peaks=find_peaks(d.center,prominence=.005)[0]
    assert len(peaks)>10
    drift=max(abs(d.mass/d.mass[0]-1))
    assert drift<1e-5
    def cycle(i,j):
        return np.sqrt(np.mean(d.dA[i:j]**2))
    summary=dict(run=name,drift=drift,cycles=len(peaks)-1,earlyA=cycle(*peaks[:2]),
                 lateA=cycle(*peaks[-2:]),gap=gap,firstPeriod=d.t[peaks[1]]-d.t[peaks[0]],
                 lastPeriod=d.t[peaks[-1]]-d.t[peaks[-2]])
    for channel,j in [('F',2),('Z',4)]:
        x,y=z[:,3,j],z[:,4,j]
        c=correlate(y,x)[len(x)-1:]/np.sqrt((x@x)*(y@y))
        lag=find_peaks(c[:3001])[0]
        for rank,i in enumerate(sorted(lag,key=lambda i:-c[i])[:3],1):
            delays.append(dict(run=name,channel=channel,rank=rank,delay=i*dt,correlation=c[i]))
    for i,j in zip(peaks,peaks[1:]):
        cycles.append(dict(run=name,t=d.t[i],period=d.t[j]-d.t[i],third=6*np.pi/(d.t[j]-d.t[i])))
    for index,data in enumerate(z.transpose(1,0,2)):
        r,M,v,g,u,h=data.T
        target=2**(index+1)
        key=dict(run=name,R=target,r=r[0])
        F=cumulative_trapezoid(v*g,d.t,initial=0)
        Z=cumulative_trapezoid(u*h,d.t,initial=0)
        if target==4:assert max(abs(v*g+u*h-d.flux))<1e-15
        loss=M[0]-M
        err=max(abs(loss-F-Z))
        if target>=4:assert err<.01*abs(loss[-1]),(name,target,err,loss[-1])
        budgets.append(dict(**key,loss=loss[-1],field=F[-1],massive=Z[-1],
                            fieldStatic=g[0]*np.trapezoid(v,d.t),massiveStatic=h[0]*np.trapezoid(u,d.t),
                            balance=err,netOverGap=loss[-1]/gap))
        # Fixed source-time windows shifted by the leading flat light travel time.
        for start in [40,220]:
            if target==32:
                for width in [100,120,140]:
                    mask=abs(d.t-(start+70+target))<width/2
                    freq,power,_=spectrum(d.t[mask],u[mask],h[mask])
                    sensitivity.append(dict(run=name,start=start,width=width,
                                            peak=freq[np.argmax(power)],power=power.sum()))
            mask=(d.t>=start+target)&(d.t<start+target+140)
            base=(d.t>=start)&(d.t<start+140)
            omega,core,_=spectrum(d.t[base],d.center[base],d.center[base])
            fundamental=omega[np.argmax(core)]
            for label,vel,stress in [('F',v,g),('Z',u,h)]:
                freq,p,err=spectrum(d.t[mask],vel[mask],stress[mask])
                order=np.rint(freq/fundamental)
                values={f'H{i}':p[order==i].sum() for i in range(1,5)}
                top=np.argmax(p)
                bands.append(dict(**key,start=start,channel=label,omega=fundamental,
                                  peak=freq[top],power=p.sum(),above=p[freq>=1].sum(),
                                  **values,other=p.sum()-sum(values.values()),parseval=err))
                if n==160 and share==25:
                    for x,y in zip(freq[freq<=2],p[freq<=2]):
                        spectra.append(dict(R=target,start=start,channel=label,omega=x,binPower=y))
    return summary

if __name__=='__main__':
    budgets=[];bands=[];spectra=[];delays=[];cycles=[];sensitivity=[]
    runs=[analyse(f) for f in sorted(root.glob('*long*.csv'))]
    assert len(runs)==7,'Wait for all seven runs before reducing'
    save('delays',delays);save('cycles',cycles)
    save('windows',sensitivity)
    save('runs',runs);save('budgets',budgets);save('bands',bands);save('spectra',spectra)
    print(len(runs),'runs, maximum spectral error',max(b['parseval'] for b in bands))
