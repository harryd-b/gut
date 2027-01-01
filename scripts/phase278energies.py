"""All fixed-pattern energies. Test two definitions of the hold."""
from phase278base import *
rows=[]
for L in [3,4,5,0]:
    data=prepare(L)
    A=data[0]
    for i,j in combinations(range(A.Q.shape[1]),2):
        ix,fixed,off,T=restrict(data,i,j)
        for step,g in [(1,1),(0,1),(1,.5),(1,2)]:
            for pin,D in enumerate([fixed,off]):
                M=joint(D,T,step*np.pi/4,g)
                E,v,gap,err=ground(M)
                if not step and pin:assert abs(E)<1e-9
                rows.append([L,step,g,pin,i,j,len(v),E,gap,err])
    print(L,len(rows),flush=True)
    save('energies','L,step,g,pin,i,j,states,E,gap,residual',rows)
    del data,A
