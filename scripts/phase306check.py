"""Cross-model checks and comparison figure."""
from phase306 import np,out,save
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(name,phase=306):
    return np.genfromtxt(out.parent/f'phase{phase}'/(name+'.csv'),names=True,delimiter=',').view(np.recarray)

gr=read('gravity');test=read('einstein')
loop=read('conformal');p=read('resonance')
old=read('resonance',305)
old=old[old.n==128]
pref=read('cone')
pref=pref[(pref.eta==1)&(pref.v>=0)][1:]
oldD=read('dispersion',305)
oldD=oldD[oldD.g>0]
assert max(abs(gr.invariant-1))<1e-7
assert max(abs(gr.clockRatio-gr.actionRatio))<1e-7
assert max(test.error[test.step==.001])<3e-5
assert max(abs(loop.invariant-1))<1e-7
assert max(abs(loop.width-loop.sr))<1e-7
assert max(abs(pref.invariant-1))>.02
rows=[]
for n in [64,128,256]:
    r=p[(p.n==n)&(p.H==18)]
    freq=r.w/r.w[0]
    decay=r.decay/r.decay[0]
    assert np.allclose(r.v,loop.v)
    print(n,max(abs(freq-loop.sr)),max(abs(decay-loop.sr)))
    if n==256:
        assert max(abs(freq-loop.sr))<2e-6
        for i,v in enumerate(loop.v):
            rows.append(dict(v=v,sr=loop.sr[i],pole=freq[i],decay=decay[i],width=loop.width[i],
                invariant=loop.invariant[i],gravityClock=gr.clockRatio[i],proper=gr.properRatio[i]))
save('comparison',rows)
fig,axes=plt.subplots(2,2,figsize=(11.5,7.3),layout='constrained')
blue,red,gray='#005e73','#ba4b21','#788494'
a,b,c,d=axes.flat
a.plot(old.v,old.frequency/old.frequency[0],'o-',color=red,label='Phase 305 clock')
a.plot(loop.v,loop.sr,color=gray,lw=3,label='Relativistic law')
a.scatter(loop.v,freq,facecolors='none',edgecolors=blue,s=55,label='Conformal pole')
a.set(title='Frequency of a moving resonance',ylabel='Frequency relative to rest')
b.plot(oldD.v,oldD.inv,'o-',color=red,label='Phase 305')
b.plot(pref.v,pref.invariant,'s-',color='#80538e',label='Preferred time term')
b.plot(loop.v,loop.invariant,'o-',color=blue,label='Conformal')
b.set(title='Energy and momentum',ylabel='Squared invariant / rest value',ylim=(.53,1.04))
c.plot(gr.v,gr.properRatio,'s-',color=red,label='Proper distance on slice')
c.plot(gr.v,gr.coordinateRatio,'o-',color=blue,label='Coordinate length')
c.set(title='Half-winding surface in gravity',ylabel='Length relative to rest')
d.plot(gr.v,gr.plus,'o-',color=blue,label='Outgoing')
d.plot(gr.v,gr.minus,'s-',color=red,label='Ingoing')
d.plot(gr.v,gr.v,ls='--',color=gray,label='Moving centre')
d.set(title='Axial null rays at the leading surface',ylabel='Coordinate speed')
for ax in axes.flat:
    ax.legend(frameon=False,fontsize=8)
    ax.set_xlabel('Speed at infinity (c = 1)' if ax in (c,d) else 'Profile speed (c = 1)')
    ax.grid(alpha=.16)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(out/'geometry.png',dpi=155)
