"""Spatial contrasts in common coordinates, retaining per-pair observables."""
from phase281intervene import *
from scipy.integrate import simpson
from functools import lru_cache
grid=np.arange(65)/64
def perm(L,W,face=False):
    if face:return np.arange((L-1)*(W-1)).reshape(L-1,W-1)[::-1].ravel()
    return np.r_[np.arange((L-1)*W).reshape(L-1,W)[::-1].ravel(),
                 (L-1)*W+np.arange(L*(W-1)).reshape(L,W-1)[::-1].ravel()]

@lru_cache(None)
def state(L,W,i,j,s):
    t=key(L,W,i,j)
    with np.load(root/'arms'/(name((*t,s))+'.npz')) as file:r=dict(file)
    keep=np.isin(r['grid'],grid)
    r['bracket']=r['E'][~keep]
    for k in ['mean','second','escape','E']:r[k]=r[k][keep]
    if t[-2:]!=(i,j):
        for k in ['mean','second','neutral','escape']:r[k]=r[k][...,perm(L,W)]
        # Reversing the column coordinate also exchanges the charge signs.
        r['mean'][:,(L-1)*W:]*=-1
        for k in ['spin','face']:r[k]=r[k][:,perm(L,W,True)]
    return r
def stats(v):
    return dict(count=len(v),net=sum(v),positive=sum(v[v>0]),negative=sum(v[v<0]),perEdge=v.mean())
def tag(case):return dict(zip(['L','W','d','x','y'],case))
def modes(v):return dict(zero=v[0],total=v[1],change=v[1]-v[0])
def process():
    links=[];scores=[];terms=[];groups=[];checks=[];raw=[];diag=[];localrows=[]
    signs=np.array([1,1,-1,-1])
    rng=np.random.default_rng(281)
    u,v=rng.normal(size=(2,2))
    assert abs(signs@[u[0]+v[0],u[1]+v[1],u[0]+v[1],u[1]+v[0]])<1e-12
    assert stats(np.array([1.,-1.]))['net']==0 and stats(np.array([1.,-1.]))['positive']==1
    for L,W,i,j in jobs:
        for s in [0,1]:
            z=state(L,W,i,j,s)
            diag.append(dict(L=L,W=W,i=i,j=j,s=s,states=int(z['states']),gap=min(z['gaps']),
                        overlap=min(z['ov']),restart=max(z['restart']),res=max(z['res'])))
            for h in range(0,65,8):
                for a,t in enumerate(layout((L,W,3,0,0))[0]):
                    f=z['mean'][h,a];q=z['second'][h,a]
                    raw.append(dict(L=L,W=W,i=i,j=j,s=s,weight=grid[h],a=t['a'],b=t['b'],neutral=int(z['neutral'][a]),
                                    mean=f,second=q,variance=q-f*f,escape=z['escape'][h,a]))
    save('diagnostics',diag);save('profiles',raw)
    for case in cases:
        L,W,d,x,y=case
        edge,face=layout(case)
        row=tag(case)
        zz=[[state(L,W,i,j,s) for i,j in arms(*case)] for s in [0,1]]
        def delta(k):
            return np.array([sum(c*z[k] for c,z in zip(signs,arr)) for arr in zz])
        E=delta('E')
        mask=delta('neutral')
        assert not mask.any()
        G=np.array([sum(c*z['second']*z['neutral']/4 for c,z in zip(signs,arr)) for arr in zz])
        V=delta('escape')
        neutral=np.array([t['r']>0 for t in edge])
        assert np.max(abs(G[:,:,neutral]-V[:,:,neutral]))<1e-10
        assert np.max(abs((G-V).sum(2)))<1e-10
        F=delta('face');S=delta('spin')
        for h in range(0,65,8):scores.append(dict(**row,weight=grid[h],**modes(E[:,h])))
        for mode,energy,g,v,f,spin in zip(modes(E),modes(E).values(),modes(G).values(),modes(V).values(),modes(F).values(),modes(S).values()):
            base=dict(**row,mode=mode)
            for h in [0,1]:
                a=-1 if h else 0
                err=energy[a]-f[a].sum()-spin[a].sum()-h*v[a].sum()
                assert abs(err)<1e-7
                terms.append(dict(**base,weight=h,energy=energy[a],face=f[a].sum(),spin=spin[a].sum(),
                                  links=h*v[a].sum(),closure=err))
                for k,info in enumerate(face):
                    localrows.append(dict(**base,weight=h,**info,face=f[a,k],spin=spin[a,k]))
            shift=energy[-1]-energy[0]
            prev=None
            for n in [8,16,32,64]:
                integral=simpson(g[::64//n],dx=1/n,axis=0)
                drift='' if prev is None else sum(abs(integral-prev))
                checks.append(dict(**base,N=n,shift=shift,error=sum(integral)-shift,drift=drift))
                prev=integral
            for k,info in enumerate(edge):
                local=dict(**base,**info,aligned=info['a']//W-x,row=info['a']%W,
                           centreCut=int(info['direction']=='long' and abs(info['a']//W+.5-(x+(d+1)/2))<=.5))
                links.append(dict(**local,integrated=integral[k],rawIntegral=simpson(v[:,k],dx=1/64),
                                  midpoint=g[32,k],rawMid=v[32,k],linkAtOne=v[-1,k]))
            for group in ['incident','first','interior','other']:
                ix=[a for a,t in enumerate(edge) if t['group']==group]
                if not ix:continue
                groups.append(dict(**base,group=group,mid=sum(g[32,ix]),**stats(integral[ix])))
            if L==5 and W==3:
                with (previous/'quadrature.csv').open() as fh:
                    ref=next(t for t in csv.DictReader(fh) if int(t['y'])==y and t['mode']==mode and t['N']=='64')
                assert abs(shift-float(ref['observed']))<1e-7
                if y==1 and mode=='change':
                    bracket=modes(delta('bracket'))['change']
                    assert bracket[0]>2e-6 and bracket[1]<-2e-6
    for n,z in [('scores',scores),('terms',terms),('groups',groups),('links',links),('faces',localrows),('quadrature',checks)]:save(n,z)
    print('max closure and drift',max(abs(t['error']) for t in checks if t['N']==64),max(t['drift'] for t in checks if t['N']==64))
if __name__=='__main__':
    process()
