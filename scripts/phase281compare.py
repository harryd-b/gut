"""Blind transfer, placement checks, and finite interventions."""
from phase281maps import *
def caseof(t):return tuple(int(t[k]) for k in ('L','W','d','x','y'))
def kernel(c):
    L,W,d,x,y=c
    I=np.eye(L*W)
    D=np.array([I[t['a']]-I[t['b']] for t in layout(c)[0]])
    G=-np.linalg.pinv(D.T@D)
    return dict(inverse=2/(d*(d*d-1)),log=np.log(d*d/(d*d-1)),
                graph=sum(sign*G[a,b] for sign,(a,b) in zip([1,1,-1,-1],arms(*c))))
def compare():
    scores={(caseof(t),float(t['weight'])):t for t in read('scores')}
    def score(c,m,w):
        return float(scores[c,w][m]) if w!='shift' else score(c,m,1)-score(c,m,0)
    preds=[];places=[]
    for mode in ['zero','total','change']:
        for w in [0,1,'shift']:
            for c in cases:
                L,W,d,x,y=c
                mirror=(L,W,d,L-2-d-x,y)
                a=score(c,mode,w)
                assert abs(a-score(mirror,mode,w))<1e-8
                if L==9 and d>3 and w!='shift':
                    for r in [(9,2,3,2,0)]+([(7,2,3,1,0)] if d==5 and x==1 else []):
                        b=score(r,mode,w)
                        for law,k in kernel(c).items():
                            coef=b/kernel(r)[law]
                            preds.append(dict(**tag(c),mode=mode,weight=w,sourceL=r[0],law=law,scale=coef,
                                              prediction=k*coef,observed=a,error=a-k*coef))
                if W==2 and d==3 and x==(L-5)//2 and L>5:
                    ref=(L-2,2,3,x-1,0)
                elif L==9 and d==3 and x<2:ref=(9,2,3,2,0)
                else:continue
                b=score(ref,mode,w)
                material=abs(b-a)>2e-6 and abs(b-a)>=.25*max(abs(a),abs(b))
                places.append(dict(**tag(c),mode=mode,weight=w,sourceL=ref[0],sourceX=ref[3],source=b,
                                   target=a,delta=a-b,material=material))
    save('predictions',preds);save('placement',places)
    for c in cases:
        L,W,d,x,y=c
        if W==2 and x<=(L-d-2)//2:
            print(c,'total0,total1,change1',*[round(score(c,m,w),9) for m,w in [('total',0),('total',1),('change',1)]])
    prev=np.genfromtxt(previous.parent/'phase278'/'reduced.csv',delimiter=',',names=True)
    checks=0
    for r in prev:
        L,i,j=map(int,[r['L'],r['i'],r['j']])
        if key(L,2,i,j) in jobs:
            assert abs(state(L,2,i,j,1)['E'][0 if r['pin'] else -1]-r['E'])<1e-8
            checks+=1
    assert checks
    print('Phase 278 regressions',checks)
    links=read('links')
    aligned=[]
    for mode in ['total','change','zero']:
        def plane(L,x):
            return {(int(t['aligned']),int(t['row']),t['direction']):float(t['integrated'])
                    for t in links if caseof(t)==(L,2,3,x,0) and t['mode']==mode}
        for L,x in [(5,0),(7,1),(9,0),(9,1)]:
            p=plane(L,x);q=plane(9,2)
            for h in sorted(p.keys()|q.keys()):
                aligned.append(dict(L=L,x=x,mode=mode,column=h[0],row=h[1],direction=h[2],
                                    source=p.get(h,''),centred9=q.get(h,''),
                                    difference=q[h]-p[h] if h in p and h in q else ''))
    save('aligned',aligned)
    idx={(caseof(t),t['mode'],int(t['a']),int(t['b'])):float(t['integrated']) for t in links}
    for t in links:
        L,W,d,x,y=caseof(t)
        a,b=sorted((L-1-z//W)*W+z%W for z in [int(t['a']),int(t['b'])])
        assert abs(float(t['integrated'])-idx[(L,W,d,L-2-d-x,y),t['mode'],a,b])<1e-7
    if '--maps' in sys.argv:return
    data=read('perturbed')
    print('perturbation residual restart gap',max(float(t['residual']) for t in data),
          max(float(t['restart']) for t in data),min(float(t['gap']) for t in data))
    db={(int(t['d']),int(t['i']),int(t['j']),int(t['step']),t['group'],float(t['inside']),float(t['outside'])):float(t['E']) for t in data}
    groups=read('groups');out=[]
    for case in selected:
        d=case[2]
        for group in ['first','interior']:
            def diff(a,b):
                vals=[]
                for s in [0,1]:
                    E=[]
                    for i,j in arms(*case):
                        if d==5:i,j=key(9,2,i,j)[-2:]
                        E.append(db[d,i,j,s,group,a,b])
                    vals.append(np.dot([1,1,-1,-1],E))
                return np.array(vals)
            f,g=[(diff(.5+h,.5)-diff(.5-h,.5))/(2*h) for h in [.002,.001]]
            deriv=modes((4*g-f)/3)
            for m,actual in deriv.items():
                z=next(t for t in groups if caseof(t)==case and t['group']==group and t['mode']==m)
                predicted=float(z['mid'])
                error=abs(actual-predicted)
                assert error<1e-6 and (abs(predicted)<=1e-6 or error<.1*abs(predicted))
                off=score(case,m,0);full=score(case,m,1)
                first=modes(diff(1,0))[m]-off
                last=full-modes(diff(0,1))[m]
                out.append(dict(d=d,group=group,mode=m,expected=predicted,coarse=modes(f)[m],fine=modes(g)[m],
                              measured=actual,error=error,first=first,last=last,interaction=last-first,
                              integrated=float(z['net']),shift=full-off))
                print(d,group,m,*[round(v,9) for v in (predicted,actual,first,last,float(z['net']),full-off)])
    save('interventions',out)
if __name__=='__main__':compare()
