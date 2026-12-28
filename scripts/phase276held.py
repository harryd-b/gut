"""Ground receivers and held energies for the same graph and dynamics."""
from phase276base import *
profiles=read('profiles',273)
cube=read('components',272)
rows=[];margins=[];traces=[]
for L in [3,5,0]:
    A,H=model(L)
    E,v=ground(A,H)
    prob=(v*v).reshape(-1,len(A.v)).sum(0)
    if L==0:assert abs(E-.49929271248766)<1e-8
    if L==5:assert abs(E-.3254644360113)<1e-8
    nodes=[4,5,6] if not L else range(1,2*L)
    energy={}
    if L==3:
        I=np.eye(2*L,dtype=int)
        def e(s):
            B,M=model(L,s=s)
            return ground(B,M)[0]
        single=[e(x) for x in I]
        for j in nodes:
            energy[j]=[e(I[0]+s*I[j])-single[0]-single[j]+E for s in [-1,1]]
    for j in nodes:
        if L==5:
            r=profiles[(profiles['case']==2)&(profiles['end']==j)][0]
            energy[j]=[r['even']-r['odd'],r['even']+r['odd']]
        elif L==0:
            r=cube[(cube['step']==1)&(cube['d']==j-3)][0]
            energy[j]=[r['opposite'],r['like']]
        margins.append([L,j,*table(A.Q,prob,j)])
    for field in [1,2]:
        R,err=response(A,H,E,v,field)
        for j in nodes:
            d=j-3 if not L else j//2+j%2
            minus,plus=energy[j]
            odd=(plus-minus)/2
            a=arrivals(abs(R[j]))
            rows.append([L,j,d,field,E,minus,plus,odd,*a,err,odd*a[2],minus*a[2],d/a[2]])
            traces.extend([L,j,field,t,z] for t,z in zip(times[::4],R[j,::4]))
        print(L,field,err,flush=True)
        save('held','L,end,d,field,E,minus,plus,odd,peak,t05,t20,t50,tAbs,gridError,tShort,krylovError,phase,oppositePhase,speed',rows)
        save('marginal','L,end,modularOdd,information,capacityFraction,pmm,pm0,pmp,p0m,p00,p0p,ppm,pp0,ppp',margins)
        save('traces','L,end,field,t,response',traces)
    del A,H,v
