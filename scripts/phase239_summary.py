"""Reproduce the measured range tables from the saved chain diagnostics."""
from pathlib import Path
import numpy as np
import csv

OUT=Path(__file__).resolve().parents[1]/'data'/'phase239'


def stats(x):
    return [x.mean(),x.std(ddof=1)/np.sqrt(len(x))]


def write(name,header,rows):
    with (OUT/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def run():
    profiles=[]
    radial=[]
    rows=[]
    for L in (6,8,10):
        d=np.minimum(np.arange(L),L-np.arange(L))
        weights=-np.sin(np.pi*d/L)**2/(2*np.sin(np.pi/L)**2)
        groups=[]
        for pairs in (32,64):
            with np.load(OUT/f'L{L}_{pairs}.npz') as f:
                h=f['obs'][:,:,2].mean(0)
                c=f['plane'].mean(0)
                p=f['power'].mean(0)
                r=f['r2']
                s=f['shells'].mean(0)
                np.testing.assert_allclose(np.fft.fft(c).real,p,atol=1e-14)
                groups.append((h,c,p,s))
        # Equal weight per independent chain, no precision fitted from data.
        groups.append(tuple(np.concatenate(a) for a in zip(*groups)))
        for tag,(h,c,p,s) in zip(('replay','independent','combined'),groups):
            R=p[:,1]/(4*np.sin(np.pi/L)**2)
            zero=p[:,0]/(4*np.sin(np.pi/L)**2)
            near=-c[:,1]
            tail=c[:,d>=2]@weights[d>=2]
            np.testing.assert_allclose(zero+near+tail,R,atol=1e-14)
            vals=[h,R,zero,near,tail,c[:,0],c[:,d>=2].sum(1),
                  c[:,d*3>=L].mean(1),c[:,L//2],s[:,r==(L//2)**2].ravel()]
            rows.append([L,tag,*[v for x in vals for v in stats(x)]])
            for i in range(L//2+1):
                profiles.append([L,tag,i,i/L,*stats(c[:,i]),*stats(c[:,i]*L**3)])
            for j,r2 in enumerate(r):
                radial.append([L,tag,r2,np.sqrt(r2)/L,*stats(s[:,j]),*stats(s[:,j]*L**6)])
            print(L,tag,'C(d) x 1e6',np.round(np.array([stats(y) for y in c.T[:L//2+1]])*1e6,4).tolist())
            print('R,zero,near,tail x 1e6',np.round(np.array([stats(x) for x in vals[1:5]])*1e6,4).tolist())
    write('plane.csv','L run d fraction C se box_C se_box',profiles)
    write('radial.csv','L run r2 fraction trace se box_trace se_box',radial)
    names='H R zero near tail contact sum_beyond far_mean half radial_half'.split()
    write('summary.csv','L run '+' '.join(k+' se_'+k for k in names),rows)


if __name__=='__main__':
    run()
