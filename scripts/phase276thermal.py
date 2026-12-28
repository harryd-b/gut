"""Faithful Gibbs clocks. Exact spectra and conditional thermal commutators."""
from phase276base import *
from scipy.special import logsumexp

rows=[];states=[];checks=[]
for L,angle,g in [(2,1,1),(2,0,1),(2,2,1),(2,1,.5),(2,1,2),(3,1,1)]:
    A,H=model(L,angle*np.pi/4,g)
    w,V=np.linalg.eigh(H.toarray())
    n=len(w)
    assert w[0]>-1e-10
    I=np.eye(2*L,dtype=int)
    nodes=[1,2,3] if L==2 else [1,2,3,4,5]
    def levels(s):
        _,M=model(L,angle*np.pi/4,g,s=s)
        return np.linalg.eigvalsh(M.toarray())
    pairs={j:[levels(I[0]+s*I[j]) for s in [-1,1]] for j in nodes}
    # Work in the source-free block of the same Gibbs state.
    # sum_ab p_a sin((E_b-E_a)t) (q0)_ab (qj)_ba
    ops=[]
    for j in range(2*L):
        q=np.tile(A.Q[:,j],2**A.p)
        ops.append(V.T@(q[:,None]*V))
    sn=np.sin(np.outer(w,times))
    cs=np.cos(np.outer(w,times))
    betas=[.5,1.,2.]
    weights=np.exp(-np.outer(betas,w)-logsumexp(-np.outer(betas,w),axis=1)[:,None])
    probs=(weights@(V**2).T).reshape(len(betas),-1,len(A.v)).sum(1)
    var=probs@(A.Q.astype(float)**2)
    assert np.max(abs(probs@A.Q))<1e-9
    for j in nodes:
        U=ops[0]*ops[j]
        Y=cs*(U@sn)-sn*(U@cs)
        responses=2*(weights@Y)/np.sqrt(var[:,0]*var[:,j])[:,None]
        minus,plus=pairs[j]
        odd=(plus[0]-minus[0])/2
        if not angle:assert abs(odd)<1e-10
        for i,beta in enumerate(betas):
            a=arrivals(abs(responses[i]))
            clock=a[2]/beta
            # Canonical weights across ++,+-,-+,-- with charge-conjugate spectra.
            logm,logp=[logsumexp(-beta*x) for x in [minus,plus]]
            logZ=logsumexp([logp,logm,logm,logp])
            gap=((beta*plus[0]+logZ)-(beta*minus[0]+logZ))/2
            mass=(logm-logp)/2
            conditional=gap-mass
            assert abs(gap-beta*odd)<1e-11
            # Fixing equal total sector masses or adding an arbitrary
            # sign-product log offset changes only inter-sector modular phases.
            eta=.1
            adjusted=((beta*plus[0]+eta)-(beta*minus[0]-eta))/2
            assert abs(adjusted-gap-eta)<1e-12
            states.append([L,angle,g,j,beta,*table(A.Q,probs[i],j)[:3]])
            rows.append([L,angle,g,j,beta,n,odd,*a,clock,gap,mass,conditional,
                         gap*clock,conditional*clock,adjusted*clock])
            if L==2 and angle==1 and g==1 and beta==1:
                for scale in [.25,1,4]:
                    b=beta/scale
                    new=scale*w
                    p=np.exp(-b*new-logsumexp(-b*new))
                    t=times/scale
                    newcs=np.cos(np.outer(new,t));newsn=np.sin(np.outer(new,t))
                    R=2*p@(newcs*(U@newsn)-newsn*(U@newcs))/np.sqrt(var[i,0]*var[i,j])
                    delay=crossing(t,abs(R),.2*max(abs(R)))
                    err=max(abs(R-responses[i]))
                    assert err<1e-10 and abs(delay*scale*odd-gap*clock)<1e-10
                    checks.append([j,scale,b,delay,scale*odd,delay*scale*odd,err])
    print(L,angle,g,n,flush=True)
    save('thermal','L,step,g,end,beta,states,odd,peak,t05,t20,t50,tAbs,gridError,tShort,modularTime,canonicalRate,sectorRate,equalMassRate,phase,equalMassPhase,shiftedPhase',rows)
    save('thermalInfo','L,step,g,end,beta,modularOdd,information,capacityFraction',states)
    save('scaling','end,scale,beta,time,odd,phase,traceError',checks)
