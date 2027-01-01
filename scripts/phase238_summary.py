"""Reproduce the phase 238 tables with NumPy alone."""
from pathlib import Path
import numpy as np
import csv

OUT=Path(__file__).resolve().parents[1]/'data'/'phase238'


def stats(x):
    means=x.mean(0)
    return means.mean(0),means.std(0,ddof=1)/np.sqrt(len(means))


def run():
    rows=[]
    for group,L in [('matched',6),('matched',8),('matched',10),('fixed',6),('fixed',8)]:
        tag='split' if group=='matched' else 'splitfixed'
        with np.load(OUT/f'{tag}{L}.npz') as data:
            obs=data['obs']
            beta=float(data['beta'])
            raw=data['modes']
            f=raw.mean(-1)
        v,e=stats(obs)
        h=obs[:,:,2]
        rho=np.mean((h[1:]-v[2])*(h[:-1]-v[2]))/h.var()
        print(L,beta,v,e,rho)
        # Mode mean vanishes by translations. Cross terms use distinct
        # independent pole pairs on the SAME field, never different fields.
        diag=np.eye(4,dtype=bool)
        for n in (1,2):
            z=f[:,:,:,:,n-1]
            k2=4*np.sin(np.pi*n/L)**2
            assert np.max(abs(raw[:,:,:,:,n-1,...,0][...,diag]))<1e-10
            assert np.max(abs(z[...,diag]))<1e-10
            for count in (8,16,32):
                y=z[:,:,:count]
                single=(y**2).sum(3).mean(2)
                naive=(y.mean(2)**2).sum(2)
                cross=(count*naive-single)/(count-1)
                def transverse(p):
                    return p[...,~diag].mean(-1)/k2
                pole=(raw[:,:,:count,:,n-1]**2).sum(3).mean((2,-1))
                p,q=stats(transverse(pole))
                a,b=stats(transverse(single))
                c,d=stats(transverse(cross))
                if count==32:
                    print(n,p,q,a,b,c,d)
                    if n==1:
                        first=transverse(cross)
                    else:
                        print('R2-R1 and SE',stats(transverse(cross)-first))
                rows.append([group,L,beta,n,count,*v,e[2],h[:,:4].mean(),h[:,4:].mean(),rho,
                             p,q,a,b,transverse(naive).mean(),c,d,single[...,diag].mean()])
    with (OUT/'results.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('group L beta mode pairs link mag H accept se_H H_aligned H_perturbed lag1_H pole_R se_pole_R pair_R se_pair_R naive_R invariant_R se_invariant_R longitudinal'.split())
        writer.writerows(rows)


if __name__=='__main__':
    run()
