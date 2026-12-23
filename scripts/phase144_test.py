"""Paired changes of C and normalized V. Run after phase144_sample."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from phase143_sample import S, shapes, polygon, mesh

s = np.asarray(S)
den = np.maximum(1,s*s)


def radial(lam):
    # Return independent integrated and endpoint predictions.
    hs = 1/np.cosh(s/2)**2
    vs = 8*np.log(np.cosh(s/2))
    predictions = [np.column_stack([hs,vs,vs,vs])]*4
    for level in lam:
        h = 1e-6
        sol = solve_ivp(lambda t,y:[y[1],-level*y[0]-y[1]/np.tanh(t)],
                        (h,4),[1-level*h*h/4,-level*h/2],dense_output=True,
                        method='DOP853',rtol=1e-12,atol=1e-14)
        assert sol.success

        def corr(t):
            y,v = sol.sol(t)
            return 2*(y+v/(level*np.tanh(t)))

        c = np.r_[1,corr(s[1:])]
        v = 4/level*np.r_[0,1-sol.sol(s[1:])[0]]
        quad = []
        for n in (16,32):
            z,w = roots_legendre(n)
            x = s[1:,None]*(z+1)/2
            y = corr(x.ravel()).reshape(x.shape)
            quad.append(np.r_[0,s[1:]*(((s[1:,None]-x)*y)@w)])
        assert np.max(abs(v-quad[-1]))<1e-9
        predictions.append(np.column_stack([c,v,*quad]))
    return np.stack(predictions,axis=-1)


def align(cache,name,d,depth,ref):
    # Original unglued nodes occur first in every refined mesh.
    nodes,_,edge = mesh(polygon(d)[0],depth)
    with np.load(cache/(name+str(depth)+'.npz')) as file:
        n = len(nodes)
        eq = np.arange(n)
        eq[:8] = 0
        for j in range(4):
            eq[edge[j,1:]] = edge[j+4,:0:-1]
        ids = np.unique(eq,return_inverse=True)[1]
        values = file['vec'][ids[:1000],:3]
    R = np.eye(7)
    if ref is not None:
        cross = values.T@ref
        R[4:,4:] = np.diag(np.sign(cross.diagonal()))
        if name=='O':
            u,_,v = np.linalg.svd(cross[:2,:2])
            R[4:6,4:6] = u@v
        assert np.max(abs(values@R[4:,4:]-ref))<.03
    return R,values


def paths(lam,name):
    eye = np.eye(7)
    for i in range(4):
        for path,j,k in [('12',0,1),('13',0,2),('23',1,2),('line',1,1),('moment',1,1)]:
            if path=='moment' and name=='O':
                continue
            for index in range(13):
                t = np.pi*index/12
                if path=='line':
                    v = (1-2*index/12)*eye[5]
                elif path=='moment':
                    p = (lam[2]-lam[1])/(lam[2]-lam[0])
                    assert 0<p<1
                    v = np.cos(t)*eye[5]+np.sin(t)*(np.sqrt(p)*eye[4]+np.sqrt(1-p)*eye[6])
                    assert abs(lam@(v[4:]**2)-lam[1])<1e-12
                else:
                    v = np.cos(t)*eye[j+4]+np.sin(t)*eye[k+4]
                if path!='line':
                    assert abs(v@v-1)<1e-12
                yield (i+1,path,index),(eye[i]+v)/np.sqrt(2),(eye[i]+eye[4+j])/np.sqrt(2)


def compute(cache,name,d,file,depth):
    previous = depth-1
    _,ref = align(cache,name,d,6,None)
    runs = []
    audit = []
    for dep,space,idx in [(previous,3,0),(depth,3,0),(depth,3,1),(depth,4,0)]:
        lam = file['lam'+str(dep)]
        rotation,_ = align(cache,name,d,dep,ref)
        mat = rotation.T@file[str(dep)+str(space)][idx]@rotation
        pred = radial(lam)
        cross = abs(mat[:,:2,:4,4:]).max()
        assert cross<1e-8
        audit.append([name,dep,space,256*(idx+1),*lam,cross,
                      abs(pred[:,2]-pred[:,3]).max(),abs(pred[:,1]-pred[:,3]).max(),
                      abs(mat[:,0]-mat[:,1]).max()])
        out = {}
        for key,z,b in paths(lam,name):
            def values(x):
                m = (mat@x)@x
                p = pred@(x*x)
                v = m[:,2]+8*np.log(np.cosh(s/2))*(x[:4]@x[:4])
                return np.stack([m[:,0],m[:,1],p[:,0],v/den,p[:,3]/den,p[:,2]/den],axis=-1)
            out[key] = (values(z),values(b),z@z,lam@(z[4:]**2)*2)
        runs.append(out)
    rows = []
    for key,(reading,baseline,norm,moment) in runs[-1].items():
        diff = np.stack([r[key][0]-r[key][1] for r in runs])
        for kind,cols,primary in [('C',[0,1,2],0),('V',[3,4],3)]:
            x = diff[:,:,cols]
            e = np.maximum(abs(x[[0,2,3]]-x[1]).max(axis=(0,2)),1e-8)
            if kind=='V':
                e = np.maximum(e,abs(diff[:,:,4]-diff[:,:,5]).max(axis=0))
            gap = np.ptp(x[-1],axis=1)
            absolute = np.stack([r[key][0][:,cols] for r in runs])
            ae = np.maximum(1e-8,abs(absolute[[0,2,3]]-absolute[1]).max(axis=(0,2)))
            ag = np.ptp(absolute[-1],axis=1)
            for i,t in enumerate(s):
                delta = diff[-1,i,primary]
                agree = gap[i]<.005 and gap[i]<=3*e[i] and ag[i]<.005 and ag[i]<=3*ae[i]
                resolved = agree and abs(delta)>max(.005,5*e[i])
                rows.append([name,depth,*key,kind,t,norm,moment,baseline[i,primary],
                             reading[i,primary],delta,
                             diff[-1,i,1] if kind=='C' else '',x[-1,i,-1],e[i],gap[i],
                             ae[i],ag[i],int(agree),int(resolved)])
    return rows,audit


if __name__ == '__main__':
    cache,folder,out = map(Path,sys.argv[1:4])
    out.mkdir(exist_ok=True,parents=True)
    for name,d in shapes():
        if name not in sys.argv[4:]:
            continue
        rows,checks = [],[]
        with np.load(folder/(name+'.npz')) as file:
            for depth in (6,7):
                if str(depth)+'4' not in file:
                    continue
                r,a = compute(cache,name,d,file,depth)
                rows.extend(r)
                checks.extend(a)
                print(name,depth,'failed',sum(1-z[-2] for z in r),'worst',max(max(z[-3],z[-5]) for z in r))
        for suffix,header,data in [
                ('tests','shape depth H path j kind s norm2 first_moment baseline reading change alternating radial e spread absolute_e absolute_spread agree resolved',rows),
                ('audit','shape depth space angles a b c cross quadrature V_identity C_matrix_spread',checks)]:
            with (out/(name+'_'+suffix+'.csv')).open('w',newline='') as stream:
                writer = csv.writer(stream,lineterminator='\n')
                writer.writerow(header.split())
                writer.writerows(data)
