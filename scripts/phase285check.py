"""Audit drift, flux balance, growth and late oscillations."""
from phase285seed import folder
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import least_squares
from scipy.signal import find_peaks
import numpy as np
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def write(name,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)

runs={}
rows=[]
for file in sorted(folder.glob('[0-9]*.csv')):
    d=np.genfromtxt(file,delimiter=',',names=True).view(np.recarray)
    runs[file.stem]=d
    e=float(file.stem.split('_')[1])
    fit=d.t<=5
    rate=least_squares(lambda g: d.coreF[fit]/d.coreF[0]-np.cosh(g*d.t[fit]),[.34]).x[0] if e else None
    loss=d.m4[0]-d.m4
    flux=cumulative_trapezoid(d.flux,d.t,initial=0)
    drift=max(abs(d.mass/d.mass[0]-1))
    reject=e<0 and 'alt' not in file.stem
    row=dict(run=file.stem,discardEndpoint=int(reject),end=d.t[-1],rate=rate,drift=drift,
             loss=loss[-1],flux=flux[-1],budget=max(abs(loss-flux)),minN=min(d.minN),
             maxQ4error=max(abs(1-d.q4)),maxDeltaC=max(d.maxDeltaC) if 'alt' in file.stem else None)
    rows.append(row)
    if not reject:
        print(file.stem,*[round(x,9) if x is not None else '-' for x in list(row.values())[2:]])
        assert drift<1e-5 and max(abs(d.degree-1))<1e-9
        if e and file.name.startswith(('160','240')):
            assert abs(rate/.345076316-1)<.02
assert len(rows)==23
write('summary',rows)
cycles=[]
for n in [100,160]:
    d=runs[f'{n}_0.001_0_1long']
    peaks=find_peaks(d.center,prominence=.01)[0]
    for i,j in zip(peaks,peaks[1:]):
        s=slice(i,j+1)
        cycles.append(dict(n=n,start=d.t[i],period=d.t[j]-d.t[i],high=d.center[i],
                           low=min(d.center[s]),rmsA=np.mean(d.dA[s]**2)**.5,
                           loss=d.m4[0]-d.m4[i]))
    print(cycles[-len(peaks)+1],cycles[-1])
write('cycles',cycles)
plt.rcParams.update({'axes.spines.right':False,'axes.spines.top':False,'font.size':10})
fig,(a,b,c)=plt.subplots(1,3,figsize=(13,4),layout='constrained')
p=runs['160_0.001_0_1long']
m=runs['240_-0.001_1_2zoomalt']
teal,red,ink='#00776a','#b54121','#243751'
for d,col,name in [(p,teal,'Outward'),(m,red,'Inward')]:
    a.plot(d.t,d.center,color=col,label=name)
a.set(xlim=(0,43),ylim=(0,.35),title='Opposite perturbations of B',ylabel='Central clock / infinity clock')
a.legend(frameon=False,loc='lower left')
b.plot(p.t,p.center,color=teal,lw=1.5)
b.axhline(.2519528345,color=ink,ls='--',label='A')
b.set(title='Outward oscillations',ylabel='Central clock / infinity clock')
b.legend(frameon=False,loc='lower right')
c.plot(p.t,(p.m4[0]-p.m4)/(.0000875386*8*np.pi),color=ink)
c.set(title='Net energy leaving the core',ylabel='Fraction of B–A mass gap')
for ax in [a,b,c]:
    ax.grid(alpha=.16)
    ax.set_xlabel('Time at infinity (model units)')
fig.savefig(folder/'evolution.png',dpi=145)
