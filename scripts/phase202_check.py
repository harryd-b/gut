"""Out-of-sample size growth, mesh stability and local probe tests."""
from pathlib import Path
import sys
import numpy as np
from phase201 import base
from phase202 import widths


def run(out):
    data = np.genfromtxt(out/'filters.csv',names=True,delimiter=',')
    freq = np.genfromtxt(out/'frequencies.csv',names=True,delimiter=',')
    def at(r,h=.1,c=2,l=0,d=np.inf):
        mask = ((data['R']==r)&(data['h']==h)&(data['upper']==c)&
                (data['lower']==l)&(data['width']==d))
        assert mask.sum()==1
        return data[mask][0]
    def change(a,b):
        return abs(a/b-1)
    results,forecast,probes = [],[],[]
    for c in [1,2,4]:
        full = at(128,c=c)['hard']-at(64,c=c)['hard']
        for l in [0,.05,.1,.2,.4,.8]:
            y = np.array([at(r,c=c,l=l)['hard'] for r in (16,32,64,128)])
            line = np.polyfit([0,1,2],y[:3],1)
            flat,log = y[:3].mean(),np.polyval(line,3)
            forecast.append([c,l,flat,log,y[3],abs(flat-y[3]),abs(log-y[3]),line[0]])
            a,b = at(64,c=c,l=l),at(128,c=c,l=l)
            diff = [b[k]-a[k] for k in ('hard','soft','mixed')]
            assert abs(sum(diff)-full)<1e-10
            mesh = change(y[2],at(64,.05,c,l)['hard'])
            size = change(y[2],y[3])
            results.append([c,l,*diff,1-abs(diff[0]/full),mesh,size,int(max(mesh,size)<.01)])
            if l in (0,.4):
                for d in widths:
                    v = [at(r,h,c,l,d) for r,h in [(64,.1),(128,.1),(64,.05)]]
                    for key in ('rate','spin'):
                        p,q,f = [t[key] for t in v]
                        probes.append([c,l,d,key,p,q,f,change(p,f),change(p,q)])
    base.save(out,'increments','upper lower hard soft mixed removed mesh radius pass_both',results)
    base.save(out,'forecast','upper lower constant logarithmic observed error_const error_log per_doubling',forecast)
    base.save(out,'probes','upper lower width quantity R64 R128 fine64 mesh radius',probes)
    rows = []
    for f in freq:
        r = f['R']
        low = min(f[name] for name in freq.dtype.names[4:])
        rows.append([r,f['h'],r**1.5*f['orientation'],low,r*low])
    base.save(out,'gap','R h scaled_orientation minimum R_times_minimum',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
