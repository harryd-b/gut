"""Summarize the registered long-distance fits without imputing misses."""
from pathlib import Path
import numpy as np
import csv

folder=Path(__file__).resolve().parents[1]/'data'/'phase248'
a=np.genfromtxt(folder/'timing.csv',delimiter=',',names=True)
assert len(a)==40
lo,hi=np.split(a,2)
for col in ('spacing','d'):
    np.testing.assert_array_equal(lo[col],hi[col])
for col in ('t05','t10','t20','first_t','max_t','slope'):
    print(col,'max relative change',np.nanmax(abs(lo[col]/hi[col]-1)))
with (folder/'fits.csv').open('w',newline='') as stream:
    w=csv.writer(stream,lineterminator='\n')
    w.writerow(['spacing','metric','exponent','ratio32','ratio64','ratio128'])
    for s in (0,4,2,1):
        b=hi[(hi['spacing']==s)&(hi['d']>=32)]
        assert np.all(b['slope']!=0)
        for col in ('t05','t10','t20','first_t','max_t','pair_beat'):
            if col=='pair_beat' and s: continue
            t=b[col]
            exponent=np.polyfit(np.log(b['d']),np.log(t),1)[0] if np.isfinite(t).all() else np.nan
            w.writerow([s,col,exponent,*(t/b['d'])])
            print(s,col,round(exponent,5),np.round(t/b['d'],5))
        print('slope, at d, peak',b['slope'],b['at_d'],b['max_amp'])
