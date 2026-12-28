"""Constrained propagation between inverse pair preparation pulses."""
from phase277base import *
from scipy.sparse.linalg import expm_multiply
rows=[];cal=[];mirror=[]
for L in [2,3,4,5]:
    for step in [0,1]:
        A,H=model(L,step*np.pi/4)
        n=len(A.v)
        mask=np.tile(A.N==2,2**A.p)
        idx=np.cumsum(mask)-1
        M=H[mask][:,mask].tocsr()
        del H
        assert not A.Q.sum(1).any()
        # Equal coherent outgoing links. Recombination projects onto the
        # very same normalised state, real in the rephased X basis.
        u=np.zeros(M.shape[0])
        for j in (1,2):
            u[idx[pathinfo(A,L,[0,j])[0]]]=1/np.sqrt(2)
        assert abs(u@u-1)<1e-12
        paths={end:[pathinfo(A,L,p)[0] for p in ps] for end,ps in routes(L)}
        endsite=2*L-1
        reverse=np.zeros_like(u)
        for j in (endsite-1,endsite-2):
            reverse[idx[pathinfo(A,L,[j,endsite])[0]]]=1/np.sqrt(2)
        balanced=(u+reverse)/np.linalg.norm(u+reverse)
        for t in [.5,1.,2.,4.]:
            x=expm_multiply(-.5j*t*M,u)
            y=expm_multiply(-.5j*t*M,reverse)
            z=expm_multiply(-.5j*t*M,balanced)
            def compare(w):
                a,b=[w[idx[k::n]] for k in (paths[endsite][0],paths[endsite][-1])]
                return fringe(a@a,b@b)
            left,right,both=map(compare,[x,y,z])
            assert abs(wrap(left[0]+right[0]))<1e-8
            assert abs(both[0])<1e-8 and abs(both[1]-1)<1e-9
            mirror.append([L,step,t,left[0],right[0],both[0],both[1],both[3]])
            assert abs(np.linalg.norm(x)-1)<1e-10
            amplitudes={}
            for end,ids in paths.items():
                vecs=[x[idx[k::n]] for k in ids]
                vals=[z@z for z in vecs]
                amplitudes[end]=vals
                for i,j in combinations(range(len(ids)),2):
                    f=fringe(vals[i],vals[j])
                    rows.append([L,step,t,end,i,j,M.shape[0],*f])
            if L==3:
                # Apply an arbitrary calibrated midpoint kick on the charge
                # pattern (+ at 0, - at 5), independently of the flux route.
                target=np.eye(6)[0]-np.eye(6)[5]
                projector=np.tile(np.all(A.Q==target,axis=1),2**A.p)[mask]
                for angle in [-.5,0,.5]:
                    y=x*np.exp(1j*angle*projector)
                    def post(end,j):
                        codes=idx[paths[end][j]::n]
                        return x[codes]@y[codes]
                    for other in [5,3]:
                        a=amplitudes[5][0];b=amplitudes[other][1]
                        before=fringe(a,b)
                        after=fringe(post(5,0),post(other,1))
                        delta=wrap(after[0]-before[0])
                        expected=0 if other==5 else -angle
                        assert abs(delta-expected)<1e-9
                        assert abs(after[1]-before[1])<1e-10
                        cal.append([step,t,other,angle,delta,after[1],after[3]])
        print(L,step,M.shape,flush=True)
        del A,M
save('pair','L,step,t,end,a,b,dimension,phase,visibility,mean,peak,p0,p90,p180,p270',rows)
save('calibration','step,t,secondEnd,kick,shift,visibility,peak',cal)
save('mirror','L,step,t,source,reversed,balanced,visibility,peak',mirror)
