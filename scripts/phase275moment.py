"""Independent longitudinal first-moment sum from unit link moves."""
from phase275base import vacuum,save
from phase272ladder import ladder_blocks
import numpy as np

rows=[]
for L in [3,4,5]:
    A,blocks=ladder_blocks(L)
    for g in ([.5,1,1.5] if L==4 else [1]):
        _,v=vacuum(blocks,g)
        strength=[]
        for j in range(3*L):
            mask=A.h==L+j
            t=A.ratio[mask]
            s=np.sqrt(np.minimum(t,1/t))
            w=np.sum(v[:,A.i[mask]]*v[:,A.j[mask]],axis=0)
            strength.append(w@s)
        arr=np.array(strength).reshape(L,3)
        leg=arr[:,:2].mean()
        rung=arr[:,2].mean()
        assert np.max(abs(arr-[leg,leg,rung]))<1e-8
        for m in range(L//2+1):
            k=2*np.sin(np.pi*m/L)
            rows.append([L,g,m,leg,rung,(k*k*leg+2*rung)/(k*k+2)])
        print(L,g,leg,rung,flush=True)
    del blocks,A,v
save('moment','L,g,m,leg,rung,expected',rows)
