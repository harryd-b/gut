"""Compare blind ringdown fits with outgoing poles and original free evolution."""
from phase288pole import *
def read(name):
    return np.genfromtxt(folder/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
if __name__=='__main__':
    fit=read('ringdown');poles=read('poles');pairs=read('pairs');cross=read('crossings')
    cycles=read('../phase286/cycles')
    matches=[];shape=[];overlap=[]
    assert len(poles)==48 and len(read('budgets'))==7
    for p in (24,25,26,23.7023):
        q=pairs[pairs.s==p/100][0] if p!=23.7023 else cross[2]
        if p!=23.7023:
            d=cycles[cycles.run==f'160_0.001_0_1long{p}']
            for row in d:
                overlap.append(dict(s=q.s,t=row.t,third=row.third,high=q.high,
                                    mismatchInWidths=(row.third-q.high)/q.decayHigh))
        x,v,om=find(p,1,.005,48,q.high-1j*q.decayHigh,vector=True)
        for run in sorted(set(fit.run)):
            if not run.endswith(str(p)):continue
            n=int(run.split('_')[0])
            r=np.arange(1,26*n+1)/n
            r=r+6*(r-np.arctan(r))
            def profile(radius):
                point=r[np.where(r<=radius)[0][-1]]
                return np.interp(point,x,v[:,1]).conjugate()/point
            for start,rank in [(30,24),(20,20),(50,28),(30,32)]:
                data=fit[(fit.run==run)&(fit.start==start)&(fit['rank']==rank)]
                obs={}
                for channel in ['Z1','Z2','Z4','Z8','F1']:
                    a=data[data['field']==channel]
                    for mode,target,g in [('low',q.low,q.decayLow),('high',q.high,q.decayHigh)]:
                        # Fits are already sorted by initial amplitude. Keep the strongest
                        # in a broad identification band even if the accuracy test fails.
                        b=a[(a.omega>.25)&(a.omega<.5)] if mode=='low' else a[(a.omega>.90)&(a.omega<.975)]
                        if not len(b):continue
                        b=b[0]
                        df=b.omega/target-1; dg=b.gamma/g-1
                        matches.append(dict(run=run,field=channel,start=start,rank=rank,mode=mode,omega=b.omega,
                            gamma=b.gamma,df=df,dg=dg,passed=int(abs(df)<.01 and abs(dg)<.2)))
                        if mode=='high':obs[channel]=b.amp*np.exp(1j*b.phase)
                if 'Z2' in obs and 'Z4' in obs:
                    measured=obs['Z4']/obs['Z2']
                    predicted=profile(4)/profile(2)
                    shape.append(dict(run=run,start=start,rank=rank,ratio=abs(measured),expected=abs(predicted),
                        phaseError=np.angle(measured/predicted),relativeAmplitudeError=abs(measured/predicted)-1))
    write('matches',matches);write('shape',shape);write('overlap',overlap)
    for channel in ['Z2','Z4','Z1','Z8','F1']:
        for mode in ('high','low'):
            selected=[m for m in matches if m['field']==channel and m['mode']==mode]
            print(channel,mode,sum(m['passed'] for m in selected),len(selected))
    primary=[m for m in matches if m['field']=='Z2' and m['rank']==24 and m['mode']=='high']
    assert len(primary)==7 and all(m['passed'] for m in primary)
    print(max(abs(m['df']) for m in primary),max(abs(m['dg']) for m in primary))
