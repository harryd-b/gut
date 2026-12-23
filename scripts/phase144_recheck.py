"""Additional spatial refinement for failed B-20 correlations at distance four."""
import csv
from pathlib import Path
import sys
import numpy as np
from phase144_sample import setup, sites, shapes
from phase144_test import align,paths,radial


def expanded(a,d):
    x,w = sites(d,5)
    v = np.exp(2j*np.pi*np.arange(256)/256)
    result = np.zeros((2,7,7))
    for j in range(0,len(x),32):
        sl = slice(j,j+32)
        y = x[sl,None]
        initial = (a.sample(x[sl])[:,None,:]*v.conj()[None,:,None]).real
        final = a.observe(y,v,4).reshape(initial.shape)
        half = a.observe(y,v,2).reshape(initial.shape)
        for k,(u,z) in enumerate(((initial,final),(half,-np.roll(half,128,axis=1)))):
            result[k] += np.einsum('i,ijk,ijl->kl',w[sl]/256,u,z,optimize=True)
    return (result+result.swapaxes(-1,-2))/2


def run(cache,folder,out):
    name = 'B-20'
    d = dict(shapes())[name]
    with (out/'B-20_tests.csv').open() as stream:
        failures = [r for r in csv.DictReader(stream) if r['agree']=='0']
    assert failures and all(r['depth']=='7' and r['kind']=='C' and float(r['s'])==4 for r in failures)
    a = setup(cache,name,d,7)
    _,ref = align(cache,name,d,6,None)
    R,_ = align(cache,name,d,7,ref)
    high = R.T@expanded(a,d)@R
    with np.load(folder/'B-20.npz') as data:
        prior = R.T@data['74'][0,-1,:2]@R
    pred = radial(a.lam)[-1,0]
    with (out/'B-20_refined.csv').open('w',newline='') as stream:
        writer = csv.writer(stream,lineterminator='\n')
        writer.writerow('H path j C flip radial change flip_change radial_change spread spatial_e delta_spread delta_spatial_e pass'.split())
        for (h,path,j),z,b in paths(a.lam,name):
            if not any((str(h),path,str(j))==(r['H'],r['path'],r['j']) for r in failures):
                continue
            def values(x):
                return np.r_[(high@x)@x,pred@(x*x)],((high-prior)@x)@x
            y,err = values(z)
            base,berr = values(b)
            de = max(abs(err-berr))
            ae = max(abs(err))
            ds = np.ptp(y-base)
            spread = np.ptp(y)
            ok = spread<.005 and spread<=3*ae and ds<.005 and ds<=3*de
            writer.writerow([h,path,j,*y,*(y-base),spread,ae,ds,de,int(ok)])
            print(h,path,j,spread,ds,ok,flush=True)


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:4]))
