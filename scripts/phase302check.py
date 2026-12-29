"""Evaluate without fitting any nonlinear target."""
from phase302 import groups,out,save,np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import cumulative_trapezoid

frozen=-.3680790544
def rms(a):
    return np.sqrt(np.mean(a*a))

def read(name,n):
    return np.genfromtxt(out/(name+str(n)+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)

stats=[]
windows=[]
series={}
for group,(_,_,cases) in dict(groups,verify=(32,.05,['reference','negative'])).items():
    for n in ([64] if group=='verify' else [8,16,32] if group=='main' else [16,32]):
        data=read(group,n)
        for tag in cases:
            a=data[data.case==tag]
            assert len(a)==881
            estimate=a['field']+a.clock+a.metric
            series[tag,n]=a,estimate
            test=a.t>=40
            mask=test&(a.amplitude>1e-4)
            train=(a.t>=12)&(a.t<=30)&(a.amp1>1e-4)
            def coeff(idx):
                x=a.current1[idx]
                return (x@estimate[idx])/(x@x) if x@x>1e-24 else np.nan
            r=a.recoil
            error=estimate-r
            pos=cumulative_trapezoid(estimate,a.t,initial=0)+a.t*a.launch
            valid=tag!='null'
            info=dict(case=tag,n=n,baseline=rms(r[test]),error=rms(error[test]),
                ratio=rms(error[test])/rms(r[test]) if valid else np.nan,
                fieldOnly=rms((a['field']-r)[test]),clockRMS=rms(a.clock[test]),metricRMS=rms(a.metric[test]),
                localRatio=rms((frozen*a.current-r)[mask])/rms(r[mask]) if mask.any() else np.nan,
                localLinearRatio=rms((frozen*a.current1-r)[mask])/rms(r[mask]) if mask.any() else np.nan,
                maskedRatio=rms(error[mask])/rms(r[mask]) if mask.any() else np.nan,
                betaFirst=coeff(train),betaLate=coeff(test&(a.amp1>1e-4)),points=mask.sum(),
                driftV=max(abs(a.drift))/a.M[0],peakV=max(abs(r)),end=a.position[-1],
                predictedEnd=pos[-1],peakQ=max(abs(a.position)),maxQerror=max(abs(pos-a.position)))
            stats.append(info)
            print(tag,n,*['%.5g'%info[key] for key in ['baseline','ratio','localRatio','betaFirst','betaLate','driftV','end','predictedEnd']])
            for start,end in [(0,34),(34,68),(68,102),(102,110)]:
                idx=(a.t>=start)&(a.t<=end)
                diff=lambda arr:arr[idx][-1]-arr[idx][0]
                windows.append(dict(case=tag,n=n,start=start,end=end,displacement=diff(a.position),
                    predicted=diff(pos),deltaV=diff(r),predictedDeltaV=diff(estimate),maxV=max(abs(r[idx]))))
save('metrics',stats)
save('intervals',windows)
for n in [8,16,32,64]:
    a,v=series['reference',n]
    b,w=series['negative',n]
    if n!=64:
        assert max(abs(a.recoil+series['mirror',n][0].recoil))<1e-10
        assert max(abs(series['null',n][0].recoil))<1e-10
    assert max(abs(v-w))<1e-14
    print('even error',n,rms(v-(a.recoil+b.recoil)/2),rms(v))
a,v=series['reference',32]
fig,axes=plt.subplots(2,2,figsize=(11,6.6),layout='constrained')
blue,red,gray='#005e73','#c14920','#77838a'
for ax,y,yhat,title,unit in [(axes[0,0],a.recoil,v,'Recoil from independent linear waves','Velocity × 10⁶'),
                              (axes[0,1],a.position,cumulative_trapezoid(v,a.t,initial=0)+a.t*a.launch,
                               'Accumulated displacement','Position × 10⁶')]:
    ax.plot(a.t,y*1e6,color=blue,lw=2.4,label='Nonlinear')
    ax.plot(a.t,yhat*1e6,color=red,lw=1.3,ls='--',label='Second order')
    ax.set(title=title,ylabel=unit,xlabel='Time')
    ax.legend(frameon=False,fontsize=8)
ax=axes[1,0]
for arr,name,color in [(a['field'],'Angular',blue),(a.clock,'Clock',red),(a.metric,'Kinetic',gray)]:
    ax.plot(a.t,arr*1e6,label=name,color=color)
ax.set(title='Three terms in the prediction',xlabel='Time',ylabel='Velocity × 10⁶',xlim=(12,28))
ax.legend(frameon=False,fontsize=8,ncol=3)
ax=axes[1,1]
selected=[s for s in stats if s['n']==32 and s['case'] in ['reference','k2','k5','cosine','flat','strong','short','long']]
x=np.arange(len(selected))
for dx,key,color,name in [(-.16,'maskedRatio',blue,'Integral'),(.16,'localRatio',red,'Local proxy')]:
    ax.bar(x+dx,[s[key] for s in selected],.32,color=color,label=name)
ax.axhline(1,color=gray,ls=':')
ax.set_xticks(x,['Ref','k=2','k=5','Cos','Flat','Strong','24','40'],fontsize=8)
ax.set(yscale='log',title='Later error relative to zero recoil',ylabel='RMS ratio (lower is better)')
ax.legend(frameon=False,fontsize=8,ncol=2,loc='upper right')
ax.set_ylim(top=9)
for ax in axes.flat:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.15)
fig.savefig(out/'recoil.png',dpi=155)
