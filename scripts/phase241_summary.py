"""Reproduce the phase 241 estimates with NumPy only."""
from pathlib import Path
import numpy as np
import csv

OUT=Path(__file__).resolve().parents[1]/'data'/'phase241'


def jack(x,mask):
    # Raw per-chain sums, allowing unequal numbers of retained records.
    count=mask.sum(0)
    y=(x*mask[:,:,None,None,None]).sum(0)
    assert (count>0).all()
    rep=(y.sum(0)-y)/(count.sum()-count)[:,None,None,None]
    return np.concatenate([(y.sum(0)/count.sum())[None],rep])


def stats(x):
    return [x[0],x[1:].std()*np.sqrt(len(x)-2)]


def check_norm(L,norm):
    # Independent position-space calculation using a separable heat kernel.
    a=np.arange(L)
    lap=2*np.eye(L)-np.roll(np.eye(L),1,0)-np.roll(np.eye(L),-1,0)
    vals,vec=np.linalg.eigh(lap)
    for b in range(1,L+1):
        for smooth in (0,1):
            kernel=(vec*np.exp(-smooth*(b/4)**2*vals/2))@vec.T
            h=kernel@(a<b)
            delta=kernel[:,0]
            grad=h-np.roll(h,1)
            z=3*(grad@grad)*(h@h)**2*(delta@delta)
            np.testing.assert_allclose(z,norm[b-1,smooth],rtol=1e-10,atol=1e-10)


def run():
    rows=[]
    tests=[]
    for L in (6,8,10):
        groups=[]
        for m in (32,64):
            with np.load(OUT/f'L{L}_{m}.npz') as f:
                p=f['flux']
                norm=f['norm']
                check_norm(L,norm)
                groups.append((p,f['valid'].all(-1)))
        groups.append(tuple(np.concatenate(pair,axis=1) for pair in zip(*groups)))
        for runname,(p,keep) in zip(('replay','independent','combined'),groups):
            estimates=jack(p,keep)
            for i,probe in enumerate(('sharp','smooth')):
                A=estimates[:,:8,:,i].mean(1)
                S=estimates[:,8,:,i]
                D=A-S
                half=L//2-1
                frac=D[:,:-1]/A[:,:-1]
                for n in range(L):
                    q=norm[n,i]
                    line=[L,runname,probe,n+1,(n+1)/L,keep.sum(),q]
                    for x in (A,S,D):
                        line+=stats(x[:,n])
                    if n<L-1:
                        for x in (A,S,D):
                            line+=stats(x[:,n]/q)
                        line+=stats(frac[:,n])
                    else:
                        line+=['']*8
                    rows.append(line)
                contrasts=[frac[:,0],frac[:,half],frac[:,half]-frac[:,0],
                           S[:,half]/norm[half,i],A[:,half]/norm[half,i],
                           S[:,half]/norm[half,i]-S[:,0]/norm[0,i]]
                tests.append([L,runname,probe,*[v for c in contrasts for v in stats(c)]])
                if runname=='combined':
                    print(L,probe,np.round([stats(c) for c in contrasts[:3]],5).tolist(),
                          np.round(np.array([stats(c) for c in contrasts[3:]])*1e6,5).tolist())
    for name,base,fields,data in [
        ('profiles','L run probe b fraction kept norm','A S D A_norm S_norm D_norm relative',rows),
        ('contrasts','L run probe','single half change half_S_norm half_A_norm change_S_norm',tests)]:
        with (OUT/(name+'.csv')).open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(base.split()+[s for k in fields.split() for s in (k,'se_'+k)])
            w.writerows(data)


if __name__=='__main__':
    run()
