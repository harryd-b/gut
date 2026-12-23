"""Aggregate gates. Keep failed and unresolved comparisons visible."""
from pathlib import Path
import csv
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def read(folder,name):
    with (folder/(name+'_tests.csv')).open() as stream:
        return list(csv.DictReader(stream))


def report(folder):
    fig,axes = plt.subplots(1,2,figsize=(10,4.4),layout='constrained')
    names = ('O','A+20','B-20')
    rows = []
    for name,color in zip(names,('#636971','#137165','#b74115')):
        data = read(folder,name)
        for depth in ('6','7'):
            for path in ('12','13','23','moment','line'):
                if path=='moment' and name=='O':
                    continue
                for kind in ('C','V'):
                    block = [r for r in data if r['depth']==depth and r['path']==path and r['kind']==kind]
                    assert len(block)==4*13*6
                    peak = max(block,key=lambda r:abs(float(r['change'])))
                    getmax = lambda key: max(abs(float(r[key])) for r in block)
                    end = max(abs(float(r['change'])) for r in block if r['j']=='12')
                    assert end<1e-8
                    rows.append([name,depth,path,kind,peak['H'],peak['j'],peak['s'],
                                 peak['change'],peak['radial'],peak['e'],getmax('spread'),
                                 getmax('absolute_spread'),sum(r['agree']=='0' for r in block),
                                 sum(r['resolved']=='1' for r in block),end])
                    if depth=='7' and kind=='C' and path in ('13','moment'):
                        a = axes[int(path=='moment')]
                        center = [r for r in block if r['H']=='1' and r['j']=='6']
                        x,y,e = np.array([[float(r[k]) for k in ('s','change','e')] for r in center]).T
                        a.errorbar(x,y,yerr=3*e,marker='o',ms=4,capsize=3,color=color,label=name)
    for a,title in zip(axes,('Rotate from lowest to highest','Reverse middle at fixed first moment')):
        a.axhspan(-.005,.005,alpha=.12,color='#748295')
        a.axhline(0,color='#68747b',lw=.6)
        a.set(title=title,xlabel='Geodesic distance',xticks=[0,.5,1,2,3,4])
        a.legend(frameon=False)
        a.grid(axis='y',alpha=.2)
    axes[0].set_ylabel('Change in normalized correlation')
    fig.suptitle('Midpoint of each path   |   bars show 3e   |   shaded region is the 0.005 floor')
    fig.savefig(folder/'correlations.png',dpi=150)
    plt.close(fig)
    with (folder/'summary.csv').open('w',newline='') as stream:
        w = csv.writer(stream,lineterminator='\n')
        w.writerow('shape depth path kind H j s peak radial e max_spread max_absolute_spread failed resolved endpoint_error'.split())
        w.writerows(rows)
    print('failed',sum(r[-3] for r in rows),'peak endpoint',max(r[-1] for r in rows))


if __name__ == '__main__':
    report(Path(sys.argv[1]))
