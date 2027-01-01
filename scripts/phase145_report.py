"""Aggregate independent method agreement and fourth-moment screens."""
from pathlib import Path
import csv
import sys
import numpy as np


def screen(folder):
    for path in sorted(folder.glob('*_fields.csv')):
        name,tag,_ = path.stem.split('_')
        data = np.genfromtxt(path,delimiter=',',names=True)
        for width in np.unique(data['width']):
            if width==0 and tag=='width':
                continue
            t = data[data['width']==width]
            def sample(m,l,g=64,a=32):
                if width==0:
                    g,a = 0,0
                x = t[(t['mesh']==m)&(t['sites']==l)&(t['time_grid']==g)&(t['angles']==a)]
                assert len(x)==40
                return x
            for depth in (6,7):
                x = sample(depth,2048)
                steps = [sample(depth-1,2048),sample(depth,512),
                         sample(depth,2048,32),sample(depth,2048,64,16)]
                delta = np.stack([abs(y['residual']-x['residual']) for y in steps])
                for i,row in enumerate(x):
                    e = max(delta[:,i])
                    yield [name,width,depth,int(row['i']),int(row['j']),row['fourth'],
                           row['wick'],row['residual'],*delta[:,i],e,
                           int(abs(row['residual'])>max(.01,5*e))]


def report(folder):
    rows = list(screen(folder))
    with (folder/'moments.csv').open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('shape width mesh i j fourth wick difference mesh_step site_step time_step angle_step e resolved'.split())
        writer.writerows(rows)
    for path in sorted(folder.glob('detector_*.csv')):
        t = np.genfromtxt(path,delimiter=',',names=True,dtype=None,encoding='utf8')
        for a,b in sorted(set(zip(t['width1'],t['width2']))):
            u = t[(t['width1']==a)&(t['width2']==b)]
            v = u[u['order']==max(u['order'])]
            assert len(v)==28 and v['passed'].all()
            print(path.stem,a,b,max(v['error']),max(v['change']))
    for name in sorted(set(r[0] for r in rows)):
        for width in sorted(set(r[1] for r in rows if r[0]==name)):
            r = [y for y in rows if y[0]==name and y[1]==width and y[2]==7]
            diag = [y for y in r if y[3]==y[4]]
            print(name,width,'range',min(y[5] for y in diag),max(y[5] for y in diag),
                  'resolved',sum(y[-1] for y in diag),sum(y[-1] for y in r))


if __name__ == '__main__':
    report(Path(sys.argv[1]))
