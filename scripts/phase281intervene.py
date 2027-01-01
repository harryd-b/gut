"""Local interventions on fixed links, with no change to the charge pairs."""
from phase281solve import *
def layout(case):
    L,W,d,x,y=case
    edges=[(a,a+W) for a in range((L-1)*W)]+[(a,a+1) for a in range(L*W) if a%W<W-1]
    faces=[(a,a+1,a+W,a+W+1) for a in range((L-1)*W) if a%W<W-1]
    def tags(e):
        r=min(abs(a//W-t)+abs(a%W-y) for a in e for t in (x,x+1,x+d,x+d+1))
        boundary=int(any(a//W in (0,L-1) or a%W in (0,W-1) for a in e))
        group=('incident' if r==0 else 'first' if r==1 else
               'interior' if all(x+1<a//W<x+d for a in e) else 'other')
        return dict(a=e[0],b=e[-1],r=r,group=group,boundary=boundary,
                    direction='face' if len(e)==4 else 'long' if e[1]-e[0]==W else 'rung')
    return [tags(e) for e in edges],[tags(e) for e in faces]
selected=[(9,2,5,1,0),(9,2,6,0,0)]
def perturb(task):
    case,i,j,s=task
    L,W,d,x,y=case
    F,D,T,H,m,esc,neutral=build(L,W,i,j,s)
    base=H.diagonal()
    rng=np.random.default_rng(1281)
    rows=[]
    for group in ['interior','first']:
        mask=np.array([t['group']==group for t in layout(case)[0]])
        assert np.all(neutral[mask])
        for a,b in [(0,1),(1,0)]+[(.5+h,.5) for h in [-.002,-.001,.001,.002]]:
            H.setdiag(base+np.repeat(esc@np.where(mask,a,b),m))
            def solve_one(k):
                e,U=eigsh(H,k=k,which='SA',v0=rng.normal(size=len(base)),tol=1e-12,ncv=18)
                return e,U[:,0],np.linalg.norm(H@U[:,0]-e[0]*U[:,0])
            e,u,r=solve_one(2)
            z,v,t=solve_one(1)
            err=abs(e[0]-z[0])
            gap=min(e[1]-e[0],2 if not s else np.inf)
            assert gap>1e-5 and max(r,t,err)<1e-8 and abs(u@v)>1-1e-7
            rows.append(dict(d=d,i=i,j=j,step=s,group=group,inside=a,outside=b,E=e[0],
                             residual=max(r,t),restart=err,gap=gap))
    return rows
if __name__=='__main__':
    tasks=[(case,i,j,s) for s in [0,1] for case in selected for i,j in arms(*case)
           if case[2]!=5 or (i,j)<=flip(9,2,i,j)]
    rows=[]
    with ProcessPoolExecutor(max_workers=3) as pool:
        for f in as_completed([pool.submit(perturb,t) for t in tasks]):
            z=f.result()
            print(z[0]['d'],z[0]['i'],z[0]['j'],z[0]['step'],flush=True)
            rows.extend(z)
            save('perturbed',sorted(rows,key=lambda t:tuple(t.values())[:7]))
