"""Velocity forecasts, momentum balance and ensemble transport."""
from phase301 import np,out,save
from scipy.integrate import cumulative_trapezoid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(name):
    return np.genfromtxt(out/(name+'.csv'),delimiter=',',names=True,dtype=None,encoding='utf8').view(np.recarray)

def rms(x):
    return np.sqrt(np.mean(x*x))

def path(a,tag='speed',launch=0):
    return a[(a.case==tag)&(a.launch==launch)]

checks=[]
fits=[]
cycles=[]
density=[]
fig,axes=plt.subplots(2,2,figsize=(11,6.6),layout='constrained')
for clock,color in zip(('flat','frozen','live'),('#76848d','#b95118','#025c77')):
    for n in (8,16,32):
        a=read(clock+str(n))
        s=path(a)
        lo=path(a,launch=-.001)
        hi=path(a,launch=.001)
        assert len(s)==881 and np.max(abs(hi.amplitude[0]-lo.amplitude[0]))<1e-14
        assert np.max(abs(s.Q-s.crossing))<.1
        for b in [s,lo,hi,path(a,'core'),path(a,'half')]:
            t=b.t
            impulse=cumulative_trapezoid(b.force,t,initial=0)
            gain=b.localP-b.localP[0]
            transfer=b.modeP-b.modeP[0]
            drift=max(abs(b.totalP-b.totalP[0]))
            error=max(abs(gain-impulse))
            E=max(abs(b.energy/b.energy[0]-1))
            checks.append(dict(clock=clock,n=n,case=b.case[0],launch=b.launch[0],mass=b.M[0],
                 null=b.null[0],energy=E,Pdrift=drift,peakModeP=max(abs(transfer)),
                 peakLocalP=max(abs(gain)),fluxError=error,peakQ=max(abs(b.Q)),peakX=max(abs(b.crossing)),
                 endQ=b.Q[-1],endV=b.V[-1]))
            assert E<1e-5
            if n==32:
                for start,end in [(0,34),(34,68),(68,102),(102,110)]:
                    window=(t>=start)&(t<=end)
                    cycles.append(dict(clock=clock,case=b.case[0],launch=b.launch[0],start=start,end=end,
                        displacement=np.diff(b.Q[window][[0,-1]])[0],impulse=np.diff(b.modeP[window][[0,-1]])[0],
                        averageV=b.V[window].mean(),peakV=max(abs(b.V[window]))))
        for threshold in (1e-4,1e-3):
            train=(s.t>=12)&(s.t<=30)&(s.amplitude>threshold)
            x=s.prediction[train]
            slope=x@s.V[train]/(x@x)
            test=(s.t>=40)&(s.amplitude>threshold)
            family=a[(a.case=='speed')&(a.t>=40)&(a.amplitude>threshold)]
            for data,tag in [(s[test],'rest'),(family,'all')]:
                v=data.V
                pred=data.prediction
                fits.append(dict(clock=clock,n=n,sample=tag,threshold=threshold,count=len(v),slope=slope,
                    unitRMSE=rms(v-pred),scaledRMSE=rms(v-slope*pred),zeroRMSE=rms(v),
                    launchRMSE=rms(v-data.launch),correlation=np.corrcoef(v,pred)[0,1],
                    memoryEnd=(hi.V[-1]-lo.V[-1])/.002,
                    memoryMean=np.mean((hi.V-lo.V)[s.t>=40])/.002))
        if n==32:
            axes[0,1].plot(s.t,(hi.V-lo.V)/.002,label=clock,color=color)
            axes[1,0].plot(s.t,s.Q*1000,label=clock,color=color)
            if clock=='live':
                axes[0,0].plot(s.t,1000*s.crossing,color='#a5adb0',label='Central crossing')
                axes[0,0].plot(s.t,1000*s.Q,color=color,label='Translation projection')
    e=read(clock+'-ensemble')
    offsets=np.unique(e.offset)
    q=np.array([e.Q[e.offset==u][-1] for u in offsets])
    signal=np.array([np.sum(e.amplitude[e.offset==u]**2) for u in offsets])
    rho=np.diff(offsets)/(np.diff(offsets)-np.diff(q))
    intensity=(signal[1:]+signal[:-1])/2
    assert min(rho)>0 and max(abs(q+q[::-1]))<1e-8
    for x,v,w in zip(-(offsets[1:]+offsets[:-1])/2,rho,intensity/intensity.mean()):
        density.append(dict(clock=clock,x=x,density=v,relativeSignal=w))
    axes[1,1].plot(-(offsets[1:]+offsets[:-1])/2,1000*(rho-1),color=color,label=clock)
    print(clock,'density',min(rho),max(rho),'signal',min(intensity)/intensity.mean(),max(intensity)/intensity.mean())
    print(checks[-5],fits[-3])
save('checks',checks)
save('fits',fits)
save('cycles',cycles)
save('density',density)
for ax,title,y in zip(axes.flat,['Live clock, initial rest','Memory of opposite launches','Projected displacement from rest','Uniform ensemble at time 110'],
    ['Position × 1000','Velocity spread / initial spread','Position × 1000','Density change per thousand']):
    ax.set(title=title,ylabel=y,xlabel='Initial centre' if ax is axes[1,1] else 'Time')
    ax.grid(alpha=.18)
    ax.legend(frameon=False,fontsize=8,ncol=3)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'guidance.png',dpi=150)

# Post-scan checks. Does a current proxy predict the small stationary-launch recoil?
extra=[]
for name in ['live16','live32','moving']:
    data=read(name)
    s=path(data)
    for case in ('speed','core'):
        initial=data[(data.case==case)&(data.t==0)]
        if name=='moving':
            assert np.ptp(initial.amplitude)<1e-12 and np.ptp(initial.V)>.00199
    for power in (0,2):
        train=s[(s.t>=12)&(s.t<=30)&(s.amplitude>1e-4)]
        x=train.prediction*train.amplitude**power
        scale=x@train.V/(x@x)
        for tag,test in [('rest',s),('all',data[data.case=='speed']),('half',path(data,'half'))]:
            a=test[(test.t>=40)&(test.amplitude>1e-4)]
            if not len(a):
                continue
            fit=scale*a.prediction*a.amplitude**power
            extra.append(dict(name=name,power=power,tag=tag,scale=scale,count=len(a),
                error=rms(a.V-fit),baseline=rms(a.V-a.launch),recoilError=rms(a.V-a.launch-fit)))
    if name=='moving':
        for case in ('core','speed'):
            hi=path(data,case,.001)
            lo=path(data,case,-.001)
            print(case,'moving memory',np.mean((hi.V-lo.V)[hi.t>=40])/.002)
save('sensitivity',extra)
fine=read('fine')
medium=read('live-ensemble')
rows=[]
for data,name in [(medium,'medium'),(fine,'fine')]:
    scale=next(e['scale'] for e in extra if e['name']==('live16' if name=='medium' else 'live32')
               and e['power']==2)
    test=data[(data.t>=40)&(data.amplitude>1e-4)&(data.offset>0)&(data.offset!=.5)]
    for u in list(np.unique(test.offset))+['pooled']:
        a=test if u=='pooled' else test[test.offset==u]
        error=rms(a.V-scale*a.prediction*a.amplitude**2)
        rows.append(dict(grid=name,offset=u,count=len(a),baseline=rms(a.V),error=error,
                         ratio=error/rms(a.V)))
save('offsets',rows)
refined=[]
for u in np.unique(fine.offset):
    a=fine[fine.offset==u]
    b=medium[medium.offset==u]
    refined.append(dict(offset=u,medium=b.Q[-1],fine=a.Q[-1],
                        mediumPeak=max(abs(b.Q)),finePeak=max(abs(a.Q))))
save('refinement',refined)
for key in ('medium','fine'):
    q=np.array([v[key] for v in refined])
    rho=1/(1-np.diff(q)*8)
    print(key,'density',min(rho),max(rho))
