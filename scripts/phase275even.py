"""Symmetric legs, odd charge conjugation. m=0 is winding, not density."""
import numpy as np
from phase272ladder import ladder_blocks
from phase275base import vacuum,save,read
from phase275spectra import measure,grid
mom=read('moment')
rows=[];lines=[]
for L in [3,4,5]:
    A,blocks=ladder_blocks(L)
    E,v=vacuum(blocks,1)
    for m in range(L//2+1):
        H,B=blocks(m,-1,1,leg_parity=1)
        q=2*np.pi*m/L
        z=np.exp(1j*q*np.arange(L))/np.sqrt(2*L)
        f=(A.F[:,0::3]+A.F[:,1::3])@z
        density=(A.Q[:,::2]+A.Q[:,1::2])@z
        np.testing.assert_allclose(density,(1-np.exp(1j*q))*f,atol=1e-12)
        u=sum(b.getH()@(w*f) for b,w in zip(B,v))
        assert abs(np.vdot(u,u).real-np.linalg.norm(v*f)**2)<1e-9
        del B
        if m==0 or 2*m==L:
            assert np.linalg.norm(H.data.imag)<1e-9
            H=H.real;u=u.real
        stats,spec,t=measure(H,E,u)
        ref=mom[(mom['L']==L)&(mom['m']==m)&(mom['g']==1)][0]
        assert abs(stats[0]*stats[1]-ref['leg'])<1e-8
        rows.append([L,m,2*np.sin(q/2),*stats])
        print(L,m,np.round(stats,6),flush=True)
        lines.extend([L,m,x,y] for x,y in zip(grid,spec))
        save('even','L,m,k,power,mean,width,peak,chi,gridError,timeError',rows)
        save('evenSpectra','L,m,energy,density',lines)
        del H,u
