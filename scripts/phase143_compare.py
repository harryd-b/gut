"""Evaluate registered paired tests. Input cache, CSV directory and shape names."""
from pathlib import Path
import sys
import csv
import numpy as np
from phase143_sample import S, shapes, CONTROLS

RULES = {'B11':(1,1,-2),'B12':(1,2,-3),'Q':(1,3,-2,-2)}


def product(c,rule):
    return np.prod([c[...,k] if k>0 else c[...,-k].conj() for k in rule],axis=0)


def angle(z,w):
    return np.angle(z*w.conj())


def controls():
    k = np.arange(9)
    c = np.exp(1j*k**2*.17)
    c[0] = 0
    d = c.copy()
    d[2] *= np.exp(.61j)
    assert np.allclose(abs(c),abs(d))
    for rule in RULES.values():
        u = product(c,rule)
        for t in (.37,1.13):
            assert abs(product(c*np.exp(1j*t*k),rule)-u)<1e-12
        assert abs(product(c.conj(),rule)-u.conjugate())<1e-12
        assert abs(angle(product(d,rule),u))>.5


def resolution(x):
    # local estimates ordered 5/1024, 6/256, 6/512, 6/1024
    return np.maximum(1e-8,abs(x[:-1]-x[-1]).max(axis=0))


def local(d):
    c = np.stack([d['local5'][:,-1],*d['local6'].swapaxes(0,1)])
    total = np.stack([d['total5'][:,-1],*d['total6'].swapaxes(0,1)])
    n = c.shape[-1]
    eye = np.eye(n)
    pairs = [(f'h{i+1}',eye[i],eye[i]) for i in range(4)]
    for i in range(4):
        for j in range(4,n):
            pairs.append((f'h{i+1}f{j-3}',(eye[i]+eye[j])/np.sqrt(2),
                          (eye[i]-eye[j])/np.sqrt(2)))
    for label,a,b in pairs:
        u,v = c@a,c@b
        delta = (abs(u)**2-abs(v)**2)*np.r_[1,np.full(8,2)]
        tail = (total@a)@a-(total@b)@b-delta.sum(axis=-1)
        gap = np.concatenate((delta,tail[...,None]),axis=-1)
        matched = np.all((abs(gap[-1])<.005)&(abs(gap[-1])<=3*resolution(gap)),axis=-1)
        for rule_name,rule in RULES.items():
            idx = np.unique(np.abs(rule))
            mask = np.ones(matched.shape,bool)
            for z in (u,v):
                amp = abs(z[-1][...,idx])
                mask &= (amp>np.maximum(.01,10*resolution(z)[...,idx])).all(-1)
            p,q = product(u,rule),product(v,rule)
            shift = p*q.conj()
            uncertainty = np.maximum(1e-8,abs(angle(shift[:-1],shift[-1])).max(0))
            diff = abs(np.angle(shift[-1]))
            resolved = mask & (diff>.1) & (diff>5*uncertainty)
            noise = []
            for eps in (.001,.01):
                perturb = eps*np.exp(1j*(.37+np.arange(9)*1.13))
                noise.append(np.maximum(abs(angle(product(u[-1]+perturb,rule),p[-1])),
                                        abs(angle(product(v[-1]-perturb,rule),q[-1]))))
            for j in range(4):
                good = np.flatnonzero(mask[:,j])
                drift = np.nan
                if len(good)>=2:
                    drift = max(abs(angle(z[-1,good,j,None],z[-1,good,j])).max() for z in (p,q))
                for i,s in enumerate(S):
                    ij = i,j
                    z,w = p[-1,i,j],q[-1,i,j]
                    yield [label,rule_name,j,s,int(mask[ij]),int(matched[ij]),abs(gap[-1,i,j]).max(),
                           z.real,z.imag,w.real,w.imag,diff[ij],uncertainty[ij],int(resolved[ij]),
                           drift,noise[0][ij],noise[1][ij]]


def global_tests(d):
    # Mesh and angular checks at 512 sites. Spatial check at 256 angles.
    m = np.stack([d['m53'][0],*d['m63'],d['m64'][0]])
    eye = np.eye(7)
    for i in range(4):
        for j in range(4,7):
            a,b = (eye[i]+eye[j])/np.sqrt(2),(eye[i]-eye[j])/np.sqrt(2)
            plus,minus = (m@a)@a,(m@b)@b
            delta = plus-minus
            e = np.maximum(1e-8,np.max(abs(delta[1:]-delta[[0,1,2,1]]),axis=0))
            moments = []
            for key in ('53','63','64'):
                g,w = d['g'+key],d['w'+key]
                def moment(vec):
                    sq = abs(g@vec)**2
                    return 1.5*(w@sq**2)/(w@sq)**2
                moments.append(moment(a)-moment(b))
            me = max(1e-8,max(abs(np.diff(moments))))
            for t,s in enumerate(S):
                for k in range(10):
                    err = e[t,k]
                    gap = delta[-1,t,k]
                    yield [f'h{i+1}f{j-3}',s,k,plus[-1,t,k],minus[-1,t,k],gap,err,
                           int(abs(gap)<.005 and abs(gap)<=3*err),moments[-1],me,
                           int(abs(moments[-1])>max(.01,5*me)),plus[-1,t].sum(),minus[-1,t].sum()]


def paths(d):
    # Orthogonal eigen-gradients. Test all three basis planes.
    eye = np.eye(7)
    for key in ('53','63','64'):
        m = d['m'+key][0]
        for j,k in ((4,5),(5,6),(4,6)):
            for t in np.linspace(0,np.pi,13):
                a = (eye[0]+np.cos(t)*eye[j]+np.sin(t)*eye[k])/np.sqrt(2)
                b = (eye[0]+eye[j])/np.sqrt(2)
                powers = (m@a)@a
                yield [key,j-3,k-3,t,abs(powers-(m@b)@b).max(),abs(powers.sum(1)-1).max()]


def table(path,head,rows):
    with path.open('w',newline='') as out:
        w = csv.writer(out,lineterminator='\n')
        w.writerow(head.split())
        w.writerows(rows)


def run(folder,out,name):
    with np.load(folder/(name+'.npz')) as d:
        table(out/(name+'_local.csv'),
              'pair rule site s usable local_match max_power_gap re_plus im_plus re_minus im_minus phase_gap e resolved drift noise001 noise01',local(d))
        if name in CONTROLS:
            table(out/(name+'_global.csv'),
                  'pair s band plus minus gap e matched fourth_gap fourth_e fourth_resolved total_plus total_minus',global_tests(d))
            table(out/(name+'_paths.csv'),'grid j k t max_gap norm_error',paths(d))


if __name__ == '__main__':
    controls()
    folder,out = map(Path,sys.argv[1:3])
    out.mkdir(exist_ok=True,parents=True)
    for name,_ in shapes():
        if name in sys.argv[3:] or 'all' in sys.argv[3:]:
            run(folder,out,name)
