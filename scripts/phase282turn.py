"""Exploratory continuation using central lapse in place of fixed gravity."""
from phase282gravity import *
rows=[]
twins=[]
for lo,hi,tol in [(1e-4,40,2e-7),(5e-5,80,2e-8)]:
    for s in [.25,.5,.75,1.]:
        k=.05
        sol=step(s,k,lo,hi,tol,solve(s,lo,hi,tol))
        for i in range(80,9,-2):
            sol=step(s,k,lo,hi,tol,sol,i/100)
            k=sol.p[0]
            t=record(s,k,lo,hi,sol)
            t['target']=i/100
            rows.append(t)
            if s==.25 and i in (26,16):
                fixed=step(s,.19,lo,hi,tol,sol)
                twins.append(record(s,.19,lo,hi,fixed))
        print(s,hi,max((a['kappa'],a['target']) for a in rows if a['outer']==hi and a['s']==s),k,flush=True)
        save('turn',rows)
for t,b in zip(rows[:144],rows[144:]):
    assert t['target']==b['target'] and t['s']==b['s']
    assert abs(t['kappa']-b['kappa'])<1e-5
for t,b in zip(twins[:2],twins[2:]):
    assert max(abs(t[x]-b[x]) for x in ('center','half','massRatio'))<1e-5
assert twins[2]['center']-twins[3]['center']>.05
save('twins',twins)
