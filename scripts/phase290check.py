"""Light-delay aligned phase averages, coherent versus complete energy and mass closure."""
from phase290pole import save
from phase290run import folder,groups
import numpy as np
import gzip,json
from scipy.integrate import cumulative_trapezoid

def read(n,p):
    return np.stack([np.frombuffer(gzip.decompress((folder/f'{n}_{p}_0.005_{i}_0_0.f64.gz').read_bytes()),dtype='<f8').reshape(-1,21) for i in range(8)])
def scan(n,p):
    data=read(n,p)
    assert data.shape==(8,2301,21) and np.isfinite(data).all()
    meta=json.loads((folder/f'seed{n}_{p}.json').read_text())
    x=np.array(meta['grid']);r=x+6*(x-np.arctan(x))
    j0=np.where(r<=.5)[0][-1]
    ref=complex(meta['low']['real'][0][j0],meta['low']['imag'][0][j0])
    t=data[0,:,0];T=data[:,:,1];excess=data[:,0,2].mean()
    D=.19*(T[:,0].mean()+p/100/r[-1])
    drift=max(np.ptp(T,axis=1)/T[:,0])
    assert drift<1e-5
    info=dict(n=n,s=p/100,excess=excess,drift=drift,relativeDrift=max(np.ptp(T,axis=1))/excess,
              meanDrift=np.ptp(T.mean(0))/excess,minN=np.min(data[:,:,3]))
    order=np.fft.fft(data,axis=0)/4
    first=order[1,:,4]/ref
    for target,j in [(16,6),(32,11),(64,16)]:
        radius=r[np.where(r<=target)[0][-1]]
        tau=radius+D*np.log(radius)
        time=t-tau
        anchor=np.interp(time,t,np.unwrap(np.angle(first)))
        phi=np.exp(-3j*anchor)
        M=data[:,:,j].mean(0)
        pf=(data[:,:,j+1]*data[:,:,j+2]).mean(0)
        pz=(data[:,:,j+3]*data[:,:,j+4]).mean(0)
        total=pf+pz
        # Exact phase Parseval decomposition. Each interior order includes both signs.
        parts=.5*(order[:,:,j+1]*order[:,:,j+2].conj()+order[:,:,j+3]*order[:,:,j+4].conj()).real[:5]
        parts[[0,4]]*=.5
        assert np.max(abs(parts.sum(axis=0)-total))<1e-18
        integral=cumulative_trapezoid(total,t,initial=0)
        for start,end in [(120,200),(210,290),(300,380),(120,380),(320,390)]:
            use=(time>=start)&(time<=end)
            l,u=np.flatnonzero(use)[[0,-1]]
            def avg(y):return np.average(y[use],weights=np.hanning(sum(use)))
            def part(idx):
                v=order[3,:,idx];g=order[3,:,idx+1]
                return .5*(avg(v*phi)*avg(g*phi).conjugate()).real,.5*avg((v*g.conjugate()).real)
            F,Fraw=part(j+1);Z,Zraw=part(j+3)
            # Integrate all signed products before any phase or frequency filtering.
            flow=(integral[u]-integral[l])/(t[u]-t[l])
            loss=(M[l]-M[u])/(t[u]-t[l])
            err=abs(flow-loss)/abs(flow)
            amp3=avg(np.interp(time,t,abs(first))**6)
            G=order[3,:,j+1]
            o=3*meta['low']['freq']
            outgoing=radius*avg(G*phi)/(-2j*o*avg(np.interp(time,t,abs(first))**3))
            linear=2*meta['low']['decay']*np.exp(-2*meta['low']['decay']*time)
            windows.append(dict(n=n,s=p/100,R=target,r=radius,delay=tau,start=start,end=end,
                flow=flow,loss=loss,closure=err,passBudget=int(err<.05),fractionRate=flow/excess,
                linearPower=excess*avg(linear),**{f'order{i}':avg(v) for i,v in enumerate(parts)},
                totalHann=avg(total),winding=avg(pf),massive=avg(pz),F3=F,Z3=Z,phaseF=Fraw,phaseZ=Zraw,
                coherentFraction=F/avg(total),scaled=F/amp3,field=abs(outgoing),phase=np.angle(outgoing)))
    print(n,p,'drift',drift,'mean/seed',info['meanDrift'],flush=True)
    return info
if __name__=='__main__':
    windows=[];runs=[]
    for n,p in groups:
        if len(list(folder.glob(f'{n}_{p}_*.gz')))==8:runs.append(scan(n,p))
    assert len(runs)==len(groups)
    save('runs',runs);save('windows',windows)
    print('groups',len(runs),'max closure',max(a['closure'] for a in windows))
    for a in windows:
        if a['R']==32:
            print(a['n'],a['s'],a['start'],*[float('%.4g'%a[k]) for k in ('flow','fractionRate','closure','F3','phaseF','field','phase')])
