"""Delete whole chains in paired contrasts, retaining the admissibility mask."""
from pathlib import Path
import numpy as np
import csv

OUT=Path(__file__).resolve().parents[1]/'data'/'phase240'


def estimate(x,keep):
    n=keep.sum(0)
    y=(x*keep).sum(0)
    assert np.all(n>0)
    loo=(y.sum()-y)/(n.sum()-n)
    return y.sum()/n.sum(),loo.std()*np.sqrt(len(n)-1)


def run():
    rows=[]
    for L in (6,8,10):
        groups=[]
        for m in (32,64):
            with np.load(OUT/f'L{L}_{m}.npz') as f:
                groups.append(tuple(f[k] for k in ('valid','R','shell','obs')))
        groups.append(tuple(np.concatenate(pair,axis=1) for pair in zip(*groups)))
        for tag,(valid,r,s,a) in zip(('replay','independent','combined'),groups):
            keep=valid.all(-1)
            assert valid[:,:,0].all()
            def report(name,x,mask=keep):
                mean,se=estimate(x,mask)
                rows.append([L,tag,name,mask.size,mask.sum(),mean,se])
                return np.round(np.array([mean,se])*1e6,5).tolist()
            all_sites=np.ones_like(keep)
            report('H',a[:,:,2])
            for i in range(8):
                report(f'valid{i}',valid[:,:,i].astype(float),all_sites)
            for k in range(2):
                q=r[:,:,:,k]
                orbit=q[:,:,:8].mean(-1)
                sym=q[:,:,8]
                key=f'n{k+1}_'
                for i in range(8):
                    report(key+f'choice{i}',q[:,:,i])
                out=[report(key+name,x) for name,x in (
                    ('mean_power',orbit),('sym',sym),('gap',orbit-sym),
                    ('reflected_minus_original',q[:,:,1]-q[:,:,0]),
                    ('original_minus_sym',q[:,:,0]-sym))]
                if tag=='combined' or k==0:
                    print(L,tag,k+1,keep.sum(),out)
            for i,kind in enumerate(('shared','disjoint')):
                report(kind+'_change',s[:,:,1,i]-s[:,:,0,i])
            for i,key in enumerate(('original','sym')):
                shared,disjoint=s[:,:,i,0],s[:,:,i,1]
                out=[report(key+'_'+label,x) for label,x in (
                    ('shared',shared),('disjoint',disjoint),('contrast',shared-disjoint))]
                if i==0:
                    for label,x in [('shared',shared),('disjoint',disjoint)]:
                        report('full_'+label,x,all_sites)
                print(key,out)
    with (OUT/'results.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('L run quantity total kept estimate se'.split())
        writer.writerows(rows)


if __name__=='__main__':
    run()
