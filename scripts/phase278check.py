"""Cross-check four-port phase scans, finite penalties and speed dependence."""
from phase278base import *
d=read('dwell');a=read('scan');c=read('contrasts')
f=read('fits');r=read('length')
assert len(r)==30 and max(read('reduced')['residual'])<1e-8
assert len(a)==81*16 and len(c)==10950
for pin in [0,1]:
    ref=c[(c['L']==3)&(c['pin']==pin)&(c['case']==1)&(c['g']==1)&(c['i']==0)&(c['k']==4)&(c['j']==1)&(c['l']==5)][0]
    ideal=d[(d['pin']==pin)&(d['penalty']==0)&(d['bare']==0)]
    assert abs(ideal['slope'][0]-ideal['slope'][1]-ref['contrast'])<1e-9
    assert min(ideal['minPeak'])>1-1e-9
    print(pin,ref)
for row in r[r['L']<=5]:
    sub=c[(c['L']==row['L'])&(c['pin']==row['pin'])&(c['case']==1)&(c['g']==1)]
    # Orientation of a given quartet may be reversed by canonical ordering.
    mask=np.all(np.sort(np.array([sub[k] for k in ['i','k','j','l']]).T,axis=1)==
                sorted(row[k] for k in ['i','k','j','l']),axis=1)
    assert np.min(abs(abs(sub['contrast'][mask])-abs(row['contrast'])))<1e-9
for i in [0,4]:
    z=d[(d['i']==i)&(d['bare']==0)&(d['pin']==0)]
    assert np.all(np.diff(abs(z['slope'][1:]-z['slope'][0]))<0)
for col in ['p0','p90','p180','p270']:
    assert min(a[col])>=0 and max(a[col])<1+1e-10
# Diagnostic only. The Phase 276 speed comes from the mobile vacuum.
rows=[]
for t in read('transfer',276):
    if t['L']!=5:continue
    for x in f[(f['L']==5)&(f['g']==1)&(f['law']==0)&(f['case']==1)]:
        rows.append([x['pin'],t['field'],t['clock'],x['local'],t['speed'],t['relativeError'],x['local']/t['speed']])
save('normalisation','pin,field,clock,coefficient,speed,clockError,ratio',rows)
print(r[r['kind']==2])
print('max holding residual',max(read('energies')['residual']))
