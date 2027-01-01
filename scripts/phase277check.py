"""Matched zero-angle subtraction and comparisons. Phases in radians."""
from phase277base import read,save,wrap
import numpy as np
f=read('fringes');pair=read('pair');echo=read('echo')
a=read('arms');checks=read('checks')
assert max(checks['error'])<1e-9
assert min(a['selected'])>0
assert len(checks)==14
def matched(data,keys):
    base={tuple(r[k] for k in keys):r for r in data[data['step']==0]}
    for r in data[data['step']==1]:
        key=tuple(r[k] for k in keys)
        yield r,base[key]
def output(r,z):
    return [r['phase'],z['phase'],wrap(r['phase']-z['phase']),r['visibility'],r['peak'],z['peak']]
rows=[]
for r,z in matched(f[f['g']==1],['L','end','t','a','b']):
    rows.append([r['L'],r['end'],r['t'],r['cross'],r['a'],r['b'],*output(r,z)])
save('contrast','L,end,t,cross,a,b,phase,baseline,delta,visibility,peak,baselinePeak',rows)
for r in echo[(echo['detector']==0)&(echo['protocol']==0)]:
    j=np.ones(len(f),bool)
    for k in ['L','end','t','step','a','b']:j&=f[k]==r[k]
    w=f[j&(f['g']==1)]
    assert len(w)==1
    assert abs(wrap(r['phase']-w[0]['phase']))<1e-8 and abs(r['peak']-w[0]['peak'])<1e-10
for s in [f,pair]:
    sym=s[(s['L']==0)|((s['end']==2*s['L']-1)&(s['a']+s['b']==s['L']-1))]
    # The one-corner launch is invariant under diagonal reflection only on
    # a square. For longer strips phase277pair tests a balanced launch.
    if s is pair:sym=sym[sym['L']==2]
    print('symmetric',len(sym),max(abs(sym['phase'])),min(sym['visibility']))
    assert max(abs(sym['phase']))<1e-7 and min(sym['visibility'])>1-1e-8
    print('minimum peak',min(s['peak']))
for s,keys in [(pair,['L','end','t','a','b']),(echo,['L','end','t','a','b','protocol','detector'])]:
    for r,z in matched(s,keys):
        if r['L']==3 and r['end']==5 and r['a']==0 and r['b']==1 and r['t']==2:
            print(tuple(r[k] for k in keys),output(r,z))
c=read('calibration')
assert np.max(abs(c['shift']+c['kick']*(c['secondEnd']==3)))<1e-10
assert np.max(read('controls')['gaugeError'])<1e-9
print('free',len(f),'echo',len(echo),'pair',len(pair))
