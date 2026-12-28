"""Tests against frozen predictions and cut profiles from solved states."""
from phase279solve import boxes,root,probes,images,jobs,save
from collections import defaultdict
import numpy as np
import csv,json

def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

data=read('energies')
print('solves',len(data),'max residual, restart, profile variation',
      [max(float(t[k]) for t in data) for k in ['residual','restart','profileError']],
      'min gap',min(float(t['gap']) for t in data))
db={tuple(int(t[k]) for k in ['L','W','i','j','step','pin']):t for t in data}
assert len(db)==len(data)==4*sum(len(jobs(*b)) for b in boxes)
def state(i,j,s):
    a,b,rx,ry,sign=min(images(L,W,i,j))
    return db[L,W,a,b,s,pin],rx,ry,sign

def cut(i,j,s,x,key):
    t,rx,ry,sign=state(i,j,s)
    z=L-2-x if rx else x
    v=np.array(json.loads(t[key])[z*W:(z+1)*W])
    if ry:v=v[::-1]
    if key=='mean':v*=sign*(-1 if rx else 1)
    return v

def C(p,s):
    i,k,j,l=p
    E=lambda a,b:float(state(a,b,s)[0]['E'])
    return E(i,j)+E(k,l)-E(i,l)-E(k,j)

profiles=[]
contrasts=[]
scores=defaultdict(list)
laws=['inverse','log','line','green','mixed']
pred=iter(read('predictions'))
for pin in [0,1]:
    for mode in ['total','change']:
        for L,W in boxes:
            vals={}
            for n,x,y,p in probes(L,W):
                t=next(pred)
                assert [str(i) for i in [L,W,pin,mode,n,x,y]]==[t[k] for k in ['L','W','pin','mode','probe','x','y']]
                zero=C(p,0)
                total=C(p,1)
                v=total if mode=='total' else total-zero
                vals[n,x,y]=v
                family='centre' if W==3 and y==1 and n!='square' else 'outer'
                err={k:v-float(t[k]) for k in laws}
                if W==3:scores[pin,mode,family,n].append(list(err.values()))
                row=dict(L=L,W=W,pin=pin,mode=mode,probe=n,x=x,y=y,family=family,
                         left=x,right=L-1-x-{'S':3,'K2':3,'K3':4,'square':1}[n],
                         below=y,above=W-1-y-int(n=='square'),zero=zero,value=v,**err)
                contrasts.append(row)
                if x==0 and y==0 and n=='S':
                    print(pin,mode,L,W,round(v,8),'tension',round(float(t['tension']),6))
            for row in contrasts:
                if (row['L'],row['W'],row['pin'],row['mode'])!=(L,W,pin,mode):continue
                n,x,y=row['probe'],row['x'],row['y']
                row['coulombCheck']={'K2':3,'K3':12}[n]*row['value']-vals['S',x,y] if n in ('K2','K3') else ''
            if mode!='total': continue
            for s in [0,1]:
                for x in range(L-3):
                    for y in range(W):
                        i=x*W+y
                        j=i+3*W
                        f=cut(i,j,s,x+1,'mean')
                        assert abs(f.sum()-1)<1e-8
                        m=cut(i,j,s,x+1,'second')
                        vac=cut(0,0,s,x+1,'second')
                        neg=-np.minimum(f,0).sum()
                        width=1/(f@f)
                        for h in range(W):
                            profiles.append(dict(L=L,W=W,pin=pin,step=s,x=x,y=y,channel=h,
                                flux=f[h],second=m[h],neutral=vac[h],excess=m[h]-vac[h],
                                negative=neg,width=width,fraction=width/W))
                        if x==y==0:print('profile',pin,s,L,W,f.round(5),round(width,5))
assert next(pred,None) is None
save('contrasts',contrasts)
save('profiles',profiles)
summary=[]
for pin in [0,1]:
    for mode in ['total','change']:
        for family in ['outer','centre']:
            values=[]
            for (p,m,f,n),errors in scores.items():
                if (p,m,f)!=(pin,mode,family):continue
                v=np.mean(np.abs(errors),axis=0)
                values.append(v)
                summary.append(dict(pin=p,mode=m,family=f,probe=n,**dict(zip(laws,v))))
            summary.append(dict(pin=pin,mode=mode,family=family,probe='mean',
                                **dict(zip(laws,np.mean(values,axis=0)))))
save('scores',summary)
