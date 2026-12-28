"""Paired live clock response and a linear Einstein-constraint check."""
from phase291seed import *
from scipy.integrate import cumulative_trapezoid
import gzip

def raw(n,i,only,a):
    path=folder/f'{n}_{target}_{np.format_float_positional(a,trim="-")}_{i}_{only}_0.f64.gz'
    value=np.frombuffer(gzip.decompress(path.read_bytes()),dtype='<f8').reshape(-1,4+4*len(radii))
    assert np.isfinite(value).all() and value[-1,0]==100
    return value

def summarize(n,i,only,a):
    seed=json.loads((folder/f'seed{n}_{target}.json').read_text())
    x=np.array(seed['grid']);r=x+6*(x-np.arctan(x))
    indices=np.array(seed['indices'])-1
    F,u,V,h,N,A,hy=fields(background(target),np.log(np.minimum(r,80)))
    w=1-target/100
    eta,z,_,_=np.array(seed['modes'][i])
    if only:eta*=0
    P=u*eta+w*hy*z/r**2
    D=u*np.gradient(eta,r)+w*hy*(np.gradient(z,r)+2*z/r)/r**2
    da=2*k*cumulative_trapezoid(D[::-1],r[::-1],initial=0)[::-1]
    predict=(da-k*P)[indices]
    plus=raw(n,i,only,a);minus=raw(n,i,only,-a)
    t=plus[:,0];lp=plus[:,4::4];lm=minus[:,4::4]
    baseline=(lp[0]+lm[0])/2
    delta=.5*np.log(lp/lm)
    scale=np.linalg.norm(predict)
    error=np.linalg.norm(delta[0]/a-predict)/scale
    tau=cumulative_trapezoid(lp,t,axis=0,initial=0)
    zsig=(plus[:,7::4]-minus[:,7::4])/2
    drift=max(np.ptp(x[:,1])/x[0,1] for x in (plus,minus))
    assert drift<1e-5
    info=dict(n=n,mode=names[i],onlyZ=only,amp=a,error=error,drift=drift,
              central=max(abs(.5*np.log(plus[:,3]/minus[:,3]))))
    for j,R in enumerate(radii):
        # Co-located frequency of an imposed coordinate reference, separate from the field.
        factors=baseline[j]/lp[:,j]
        y=zsig[:,j]
        idx=np.where((y[:-1]<0)&(y[1:]>=0)&(t[:-1]<48))[0]
        zeros=t[idx]-.2*y[idx]/(y[idx+1]-y[idx])
        proper=np.interp(zeros,t,tau[:,j])
        real=lambda values:2*np.pi/np.median(np.diff(values)) if len(values)>2 else None
        stats.append(dict(**info,R=R,r=r[indices[j]],clock=baseline[j],
                          peak=max(abs(delta[:,j])),clockSensitivity=max(abs(delta[:,j]))/a,
                          inversePeak=max(abs(factors-1)),tau=tau[-1,j],
                          tauChange=tau[-1,j]-100*baseline[j],initial=delta[0,j]/a,
                          linear=predict[j],crossings=len(zeros),coordMeasured=real(zeros),
                          properMeasured=real(proper)))
        if n==80 and a==.0001 and R in (.125,.5,2,8,32):
            for m in range(0,len(t),2):
                live.append(dict(mode=names[i],onlyZ=only,R=R,t=t[m],lapse=lp[m,j],
                                 tau=tau[m,j],deltaLog=delta[m,j],inverse=factors[m],
                                 speed=plus[m,5+4*j],z=zsig[m,j]))
    return info
if __name__=='__main__':
    stats=[];live=[]
    runs=[summarize(*j) for j in jobs]
    write('modulation',stats);write('live',live);write('runs',runs)
    for row in stats:
        if row['n']==80 and row['R']==.5 and row['amp']==.0001:print(row)
    print(max(r['error'] for r in runs),max(r['drift'] for r in runs))
