"""Cross-check symmetry, radial differences and probe weights."""
from phase271base import root
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def read(name):
    a=np.genfromtxt(root/(name+'.csv'),delimiter=',',names=True)
    assert np.max(a['residual'])<1e-8
    return a

a=read('finite')
v=a['connected'][2:]
np.testing.assert_allclose(v,a['E'][2:]+a['E'][0]-2*a['E'][1],atol=1e-12)
r=np.sqrt(a['d'][2:])
x=-1/r
print('increment ratio, model vs Coulomb',np.diff(v)[0]/np.diff(v)[1],np.diff(x)[0]/np.diff(x)[1])
print('pairwise coefficients',np.diff(v)/np.diff(x))
s=read('square')
assert max(abs(s['quadratic']-s['finiteDiff']))<2e-6
c=read('cube')
for d in [2,3]:
    u=c[c['d']==d]
    np.testing.assert_allclose(u['connected'][:6],u['connected'][6:],atol=1e-9)
b=read('odd')
l=read('ladder')
assert np.all(b['gap']>=l['gap']-1e-8)
for L in [3,4]:
    for k in ['gap','fluxFraction','orientationFraction']:
        np.testing.assert_allclose(b[k][(b['L']==L)&(b['m']==1)],b[k][(b['L']==L)&(b['m']==-1)],atol=1e-7)

fig,(left,right)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
green='#006c79'
red='#ba4723'
left.axhline(0,color='#849197',lw=1)
z=np.linspace(1,np.sqrt(3),100)
left.plot(z,1000*np.interp(-1/z,x[[0,-1]],v[[0,-1]]),'--',color=red,label='C − A/r through endpoints')
left.scatter(r,v*1000,s=55,color=green,label='Dynamical cube',zorder=4)
left.set(xticks=r,xticklabels=['1','√2','√3'],xlabel='Euclidean separation (edges)',ylabel='1,000 × connected energy',title='Screened pair at θ = π/4, g = 1')
left.legend(frameon=False,loc='lower right')
take=(b['L']==4)&(b['m']>=0)
k=b['m'][take]
right.bar(k-.17,l['gap'][take],.34,color='#99afb9',label='Lowest level')
right.bar(k+.17,b['gap'][take],.34,color=green,label='Lowest leg-odd level')
right.set(xticks=k,xticklabels=['0','±1','2'],xlabel='Momentum index m',ylabel='Excitation energy',title='Four-cell ladder',ylim=(0,2.25))
right.legend(frameon=False,loc='upper left')
for ax in [left,right]:
    ax.spines[['top','right']].set_visible(False)
fig.savefig(root/'orientation.png',dpi=150)
