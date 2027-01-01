"""Compare complex predictions with the longer evolutions, without calibration."""
from phase290pole import folder,save,np

def read(name):
    return np.genfromtxt(folder/(name+'.csv'),names=True,delimiter=',').view(np.recarray)
if __name__=='__main__':
    data=read('windows')
    full=np.concatenate([read('poles'),read('fine')]).view(np.recarray)
    fine=full[(full.h==.0025)&(full.R==40)&(full.eta==.02)&(full['shift']==0)]
    rows=[]
    for a in data[(data.n==60)&(data.R==32)]:
        pred=fine[(fine.s==a.s)&(fine.probe==32)][0]
        angle=np.angle(np.exp(1j*(a.phase-pred.phase)))
        err=abs(a['field']*np.exp(1j*angle)-pred.total)
        rows.append(dict(s=a.s,start=a.start,end=a.end,actual=a['field'],prediction=pred.total,
                         phaseDifference=angle,complexError=err,ratio=pred.ratio))
    save('comparison',rows)
    for start,end in [(120,200),(210,290),(300,380),(120,380),(320,390)]:
        sub=[r for r in rows if r['start']==start and r['end']==end]
        print(start,end,'relative L2 error',np.linalg.norm([x['complexError'] for x in sub])/np.linalg.norm([x['actual'] for x in sub]))
    assert len(data)==120 and len(rows)==35
    for radius in (16,32,64):
        a=data[(data.n==60)&(data.R==radius)]
        for start,end in set(zip(a.start,a.end)):
            z=np.sort(a[(a.start==start)&(a.end==end)],order='s').view(np.recarray)
            assert len(z)==7 and z.s[z.F3.argmin()]==.2375
            assert min(np.diff(z.flow))>0 and min(np.diff(z.fractionRate))>0
    assert max(data.closure)<.05
    print('closure',max(data.closure),'failed',sum(data.passBudget==0))
    print('mean mass drift in units of perturbation',max(read('runs').meanDrift))
    for a in sorted(data[(data.start==300)&(data.R==32)],key=lambda a:a.s):
        print(a.n,a.s,*[float('%.5g'%value) for value in (a.flow,a.fractionRate,a.totalHann/a.linearPower,a.order1/a.totalHann,a.F3,a.F3/a.totalHann,a.phaseF,a.massive)])
    for a in data[(data.s==.2375)&(data.start==300)]:
        print('dip',a.n,a.R,a.flow,a.F3,a.closure)
    for a in sorted(fine[fine.probe==32],key=lambda a:a.s):
        print('cubic',a.s,*[round(x,6) for x in (a.total,a.pole,a.background,a.angle,a.ratio)])
