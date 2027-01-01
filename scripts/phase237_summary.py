"""Chain jackknife summaries. No resampling or GPU required."""
import numpy as np
from pathlib import Path
import csv
OUT=Path(__file__).resolve().parents[1]/'data'/'phase237'


def write(name,header,rows):
    with (OUT/name).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(header.split())
        writer.writerows(rows)


def jack(x,stat):
    v=stat(x)
    n=x.shape[1]
    sub=np.array([stat(np.delete(x,i,axis=1)) for i in range(n)])
    return v,np.sqrt(n-1)*sub.std(axis=0)


def summary(z):
    power=np.abs(z-z.mean(axis=(0,1)))**2
    P=power.mean(axis=(0,1))
    T=P[~np.eye(4,dtype=bool)].reshape(4,3).mean(axis=1)
    return np.array([T.mean(),np.trace(P)/4,*T])


def run():
    basic,results=[],[]
    for i in range(6):
        with np.load(OUT/f'case{i}.npz') as d:
            L=int(d['L'])
            beta=float(d['beta'])
            obs=d['obs']
            m=d['modes'].reshape(*obs.shape[:2],4,2,2,4,3)
        v,se=jack(obs,lambda a:a.mean(axis=(0,1)))
        cold,hot=obs[:,:4].mean(axis=(0,1)),obs[:,4:].mean(axis=(0,1))
        basic.append([i,L,beta,*v,*se,cold[0],hot[0],cold[1],hot[1]])
        assert abs(cold[0]-hot[0])<.01
        if not i:
            assert abs(v[2]-1/8)<.001
        for k in (1,2):
            z=m[:,:,:,k-1,0]+1j*m[:,:,:,k-1,1]
            for label,x in [('plus',z[...,0]),('minus',z[...,1]),
                            ('mean',z[...,:2].mean(axis=-1)),
                            ('difference',(z[...,0]-z[...,1])/2),('smooth',z[...,2])]:
                p2=(2*np.sin(np.pi*k/L))**2
                P,err=jack(x,summary)
                T,lon=P[:2]
                if label=='difference':
                    assert lon<1e-22
                results.append([i,L,beta,k,label,p2,T,err[0],lon,err[1],
                                lon/T if T else '',T/p2,err[0]/p2,*P[2:]])
                if k==1 and label in ('mean','difference','smooth'):
                    print(i,label,'T/k2,SE,L/T',np.round([T/p2,err[0]/p2,lon/T if T else 0],9))
    write('vacuum.csv','case L beta link magnetization hits defects abs_div se_link se_mag se_hits se_defects se_abs_div cold_link hot_link cold_mag hot_mag',basic)
    write('response.csv','case L beta k estimator k2 transverse se_T longitudinal se_L L_over_T apparent_Z se_Z T0 T1 T2 T3',results)
    data=np.loadtxt(OUT/'clusters.csv',skiprows=1,delimiter=',',dtype=int)
    rows=[]
    for i in range(1,5):
        d=data[data[:,0]==i]
        assert len(d)==768
        a=d[:,4:].sum(axis=0)
        rows.append([i,*a,a[1]/a[0] if a[0] else '',a[4]/a[2] if a[2] else ''])
    write('connectivity.csv','case links closed_links closed_components zero_net four_link wrapping closed_link_fraction four_fraction',rows)
    print(rows)


if __name__=='__main__':
    run()
