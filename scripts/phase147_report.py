"""Apply the registered refinement screens to conditional controls."""
import csv
from pathlib import Path
import sys
import math


def read(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def screen(folder):
    data={}
    for tag in ('dev','fresh'):
        rows=read(folder/(tag+'_probes.csv'))
        for i in sorted(set(r['probe'] for r in rows)):
            rs=[r for r in rows if r['probe']==i]
            end={r['skew']:r for r in rs}
            assert all(int(r['passed']) for r in end.values())
            assert max(float(r[k]) for r in end.values() for k in ('step','gap'))<1e-9
            a,b=(float(end[s]['direct']) for s in ('-1','1'))
            v=float(end['0']['variance'])
            print('probe',i,a,b,'sigma',math.sqrt(v),'N for 5 standard errors',
                  math.ceil(50*v/(a-b)**2) if a!=b else 'none')
        for r in read(folder/(tag+'_fields.csv')):
            key=(r['shape'],int(r['field']),int(r['probe']))
            idx=tuple(int(r[k]) for k in ('depth','sites','angles'))
            assert idx not in data.setdefault(key,{})
            data[key][idx]=r
    assert len(data)==171
    for key,table in sorted(data.items()):
        best=table[7,2048,64]
        assert len(table)==9
        def values(r):
            return float(r['marked'])-float(r['uniform']),float(r['excess_variance'])
        contrast,var=values(best)
        assert abs(float(best['marked'])+float(best['reverse'])-2*float(best['uniform']))<1e-12
        if key[2]:
            assert contrast*float(best['skew'])*(3-2*key[2])>0
        changes=[values(table[idx]) for idx in [(6,2048,64),(7,512,64),(7,2048,32)]]
        tests=[]
        for i,x in enumerate((contrast,var)):
            e=max(abs(x-v[i]) for v in changes)+1e-9
            tests.extend([x,e,int(abs(x)>max(1e-6,10*e))])
        yield [*key,best['marked'],best['reverse'],best['uniform'],*tests,best['on_off_sd']]


if __name__=='__main__':
    folder=Path(sys.argv[1])
    rows=list(screen(folder))
    with (folder/'summary.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('shape field probe marked reverse uniform contrast e resolved variance ev var_resolved on_off_sd'.split())
        writer.writerows(rows)
    for i in range(3):
        part=[r for r in rows if r[2]==i]
        print(i,'resolved',sum(r[8] for r in part),sum(r[11] for r in part),
              'var range',min(r[9] for r in part),max(r[9] for r in part))
        if i:
            print('unresolved',[(r[0],r[1]) for r in part if not r[8]])
            print('B-20 H0',next(r for r in part if r[:2]==['B-20',0]))
