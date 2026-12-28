"""Assume common sudden source onset at t=0. No fitted amplitudes or delays."""
from phase290compare import read,np,save
if __name__=='__main__':
    data=read('windows')
    full=read('extra')
    main=full[(full.h==.005)&(full.R==40)&(full.probe==32)&(full['shift']==0)]
    rows=[]
    for d in data[(data.n==60)&(data.R==32)]:
        poles=np.sort(main[main.s==d.s],order='upper').view(np.recarray)
        assert len(poles)==3 and min(np.diff(poles.upper))>.001
        t=np.arange(d.start,d.end,.2)
        q=poles[0]
        weights=np.hanning(len(t))*np.exp(-q.drivingDecay*t)
        actual=d['field']*np.exp(1j*d.phase)
        pred=q.total*np.exp(1j*q.phase)
        row=dict(s=d.s,start=d.start,end=d.end,measured=abs(actual),steadyError=abs(actual-pred))
        for i,p in enumerate(poles,1):
            transient=np.exp(((p.drivingDecay-p.poleDecay)-1j*(p.upper-p.omega))*t)
            pred-=p.pole*np.exp(1j*p.polePhase)*np.average(transient,weights=weights)
            row[f'error{i}']=abs(pred-actual)
            row[f'prediction{i}']=abs(pred)
        rows.append(row)
    save('age',rows)
    for start,end in [(120,200),(210,290),(300,380),(120,380),(320,390)]:
        sample=[r for r in rows if r['start']==start and r['end']==end]
        print(start,end,*[round(np.linalg.norm([x[label] for x in sample])/np.linalg.norm([x['measured'] for x in sample]),4) for label in ['steadyError','error1','error2','error3']])
