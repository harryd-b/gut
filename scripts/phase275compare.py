"""Longitudinal first-moment identity, dispersion comparison and static relaxation."""
from phase275base import read,save,previous
import numpy as np
odd=read('summary')
even=read('even')
mom=read('moment')
t=read('time')
clock=read('clocks')
assert len(odd)==42 and len(even)==8
for data in [odd,even]:
    print('convergence',max(data['gridError']),max(data['timeError']))
    assert max(data['gridError'])<1e-4 and max(data['timeError'])<1e-7
assert max(clock['leakFraction'])<1e-8
assert max(abs(clock['Krate'][::3]-clock['Krate'][2::3]))<1e-7
grad=odd[odd['field']==0]
err=[]
for x in grad:
    ref=mom[(mom['L']==x['L'])&(mom['g']==x['g'])&(mom['m']==x['m'])][0]
    err.append(abs(x['power']*x['mean']-ref['expected']))
print('sum rule',max(err))
assert max(err)<1e-8

def samples():
    for parity,arr in [(1,grad[grad['g']==1]),(0,even)]:
        for a in arr:
            if parity==0 and a['m']==0:continue
            yield [a['L'],parity,a['m'],a['k']**2+2*parity,a['mean'],a['peak']]
data=np.array(list(samples()))
fit=data[:,0]<5
lam=data[:,3]
y=data[:,4]
X=np.column_stack([np.ones(len(y)),lam])
models=[X,np.column_stack([X[:,0],np.sqrt(lam)]),np.sqrt(lam[:,None])]
pred=[]
for model in models:
    c=np.linalg.lstsq(model[fit],y[fit],rcond=None)[0]
    p=model@c
    pred.append(p)
    print('fit',c,'L5 RMS',np.mean((p-y)[~fit]**2)**.5,'max',max(abs(p-y)[~fit]))
save('comparison','L,legOdd,m,lambda,mean,peak,affine,offsetLinear,linear',np.column_stack([data,*pred]))
print(data.round(4))
for i in [0,1,2]:
    r=t[(t['field']==i)&(t['L']==5)&(t['m']==1)&(t['t']==2)][0]
    print('time',i,r['real'],r['imag'],abs(r['real']+1j*r['imag']))
rows=[]
for r in read('modes',previous):
    if r['step']==0:continue
    # For a 2x2 static susceptibility the diagonal stiffness at fixed
    # circulation is inverse chi_LL divided by (1-rho^2).
    rho=r['mixing']
    relaxed=1/r['gradChi']
    fixed=relaxed/(1-rho*rho)
    rows.append([r['L'],r['g'],r['m'],rho,fixed,relaxed,rho**2])
save('relaxation','L,g,m,rho,fixed,relaxed,fraction',rows)
print('largest fractional reduction',max(r[-1] for r in rows))
