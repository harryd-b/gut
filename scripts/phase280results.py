"""Reconstruct contrasts, test derivatives and quantify attribution."""
from phase280solve import *
from scipy.integrate import simpson
def load(name):
    with (root/(name+'.csv')).open() as f:
        rows=list(csv.DictReader(f))
    print(name,len(rows),'max residual, restart',*[max(float(t[k]) for t in rows) for k in ('res','restart')])
    return {(int(t['i']),int(t['j']),int(t['step']),t['label']):t for t in rows}
def C(db,p,l,key='E'):
    v=[sum(sign*float(db[i,j,s,str(l)][key]) for (i,j),sign in zip(pairs(p),[1,1,-1,-1])) for s in [0,1]]
    return np.array([*v,v[1]-v[0]])
def modes(v):return dict(zip(['zero','total','change'],v))

db=load('refined')
fine=np.arange(1025)/1024
der=[]
for i,j in sorted(primary):
    for s in [0,1]:
        def E(x,k='E'):return float(db[i,j,s,str(x)][k])
        z=np.array([E(x) for x in fine])
        assert min(np.diff(z))>=-1e-10 and max(np.diff(z,2))<1e-10
        for x in [.25,.5,.75]:
            g=E(x,'V')
            a,b=[(E(x+h)-E(x-h))/(2*h) for h in [.002,.001]]
            der.append(dict(i=i,j=j,step=s,weight=x,expected=g,coarse=a,fine=b,error=b-g,richardson=(4*b-a)/3-g))
write('derivatives',der)
print('max derivative error',max(abs(t['error']) for t in der))
assert max(abs(t['richardson']) for t in der)<1e-5
curve=[];quad=[];brackets=[]
for name,_,y,p in tests:
    if name!='K3':continue
    V=np.array([C(db,p,x) for x in fine])
    for x,v in zip(fine,V):curve.append(dict(y=y,weight=x,**modes(v)))
    for h,k in enumerate(modes(V[0])):
        a=V[:,h]
        print(y,k,'range',a.min(),a.max())
        for t in np.flatnonzero(a[1:]*a[:-1]<0):
            if k=='zero' and t==0:continue
            u=t;v=t+1
            floor=2e-6 if k=='change' else 1e-6
            while u>0 and abs(a[u])<=floor:u-=1
            while v<1024 and abs(a[v])<=floor:v+=1
            brackets.append(dict(y=y,mode=k,left=fine[t],right=fine[t+1],low=a[t],high=a[t+1],
                                 resolvedLeft=fine[u],resolvedRight=fine[v]))
            print(brackets[-1])
    last=None
    for N in [8,16,32,64]:
        vals=np.array([simpson(np.array([C(db,p,x,k) for x in fine[::1024//N]]),dx=1/N,axis=0)
                       for k in ['B','P','near']])
        for h,k in enumerate(modes(V[0])):
            b,c,n=vals[:,h]
            d=V[-1,h]-V[0,h]
            quad.append(dict(y=y,mode=k,N=N,occupied=b,correction=c,near=n,far=b+c-n,
                             observed=d,error=b+c-d,variation='' if last is None else max(abs(vals[:,h]-last[:,h]))))
        last=vals
        if N==64:print('integral',quad[-1])
write('quadrature',quad)
assert all(max(abs(t['error']),t['variation'])<1e-5 for t in quad if t['N']==64)
write('curve',curve)
if brackets:write('brackets',brackets)
if '--partial' in sys.argv:sys.exit()
a=load('main')
assert len(a)==312
print('minimum gap and overlap',*[min(float(t[k]) for t in a.values()) for k in ['gap','overlap']])
for i,j in jobs:
    for s in [0,1]:
        ev=[]
        for x in fine[::128]:
            key=(i,j,s,str(x))
            e=float(a[key]['E'])
            ev.append(e)
            if (i,j) in primary:assert abs(e-float(db[key]['E']))<1e-8
        assert min(np.diff(ev))>=-1e-10 and max(np.diff(ev,2))<1e-9
corners=[];out=[];checks=[]
for name,x,y,p in tests:
    tags=dict(probe=name,x=x,y=y)
    for l in list(fine[::128])+['B','P','far','near']:
        out.append(dict(**tags,label=l,**modes(C(a,p,l))))
    for split,l,r in [('reference','B','P'),('incident','far','near')]:
        u,v,w,z=[C(a,p,t) for t in [0.,l,r,1.]]
        for h,k in enumerate(modes(u)):
            A,B,I=(v-u)[h],(w-u)[h],(z-w-v+u)[h]
            t=dict(**tags,mode=k,split=split,off=u[h],first=v[h],second=w[h],full=z[h],
                   firstEffect=A,secondEffect=B,interaction=I,firstLast=A+I,secondLast=B+I)
            corners.append(t)
            if name=='K3' and k=='change':print(t)
    if name=='S':
        for weight in fine[::128]:
            S=C(a,p,weight)
            for n,xx,yy,pp in tests:
                if n=='S' or y!=yy or x!=xx:continue
                val=C(a,pp,weight)*(3 if n=='K2' else 12)-S
                checks.append(dict(y=y,x=x,probe=n,weight=weight,**modes(val)))
write('contrasts',out)
write('corners',corners)
write('coulomb',checks)
placement=[]
for t in out:
    if t['y']!=0:continue
    r=next(z for z in out if z['y']==1 and all(z[k]==t[k] for k in ['probe','x','label']))
    placement.append(dict(probe=t['probe'],x=t['x'],label=t['label'],
                          **{k:r[k]-t[k] for k in ['zero','total','change']}))
write('placement',placement)
assert all(abs(t['secondEffect'])<1e-8 and abs(t['interaction'])<1e-8
           for t in corners if t['split']=='incident' and t['probe']=='K3')
for k in ['total','change']:
    print(k,'min abs residual',[min(abs(t[k]) for t in checks if t['probe']==p) for p in ['K2','K3']])
print('smallest absolute change residual',min(abs(t['change']) for t in checks))
