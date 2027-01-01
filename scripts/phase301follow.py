"""Moving-frame sensitivity and independent finer ensemble."""
from phase301 import run,save,np
import sys
if sys.argv[1]=='frame':
    cases=[(tag,off,.12,u) for tag,off in [('core',0),('speed',.5)] for u in (-.001,0,.001)]
    save('moving',run('live',1/16,cases,True))
else:
    rows=[]
    for group in np.array_split(np.linspace(0,2,17),3):
        data=run('live',1/32,[('ensemble',v,.12,0) for v in group])
        rows.extend(r for r in data if r['t']%0.5==0)
    save('fine',rows)
