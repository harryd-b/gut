"""Clock profiles, canonical kinetic weights and open radial phase matching."""
from phase291seed import *
from phase288pole import coeff,exterior,diags,splu
from scipy.integrate import cumulative_trapezoid
from scipy.optimize import brentq
from scipy.linalg import eig

def schur(x,p,g,h,omega,cuts,scale=1):
    # Return the two outward canonical momentum maps at each radial interface.
    b,base,live=coeff(x,p,g)
    pot=base+live
    edge=-coeff(x-h/2,p,g)[0]/h
    wt=np.full(len(x),h);wt[-1]*=.5
    main=-edge.copy();main[:-1]-=edge[1:]
    onsite=np.column_stack([pot[0],pot[1]])-(omega**2/b)[:,None]
    diag=(main[:,None]+wt[:,None]*onsite).astype(complex)
    diag[-1]-=[rad.impedance(x[-1],omega,m,1) for m in (0,1)]
    side=np.zeros(2*len(x)-1);side[::2]=wt*pot[2]
    off=np.repeat(edge[1:],2)
    M=diags([off,side,diag.ravel(),side,off],[-2,-1,0,1,2],format='csc')/scale
    I=np.eye(2)
    for R in cuts:
        i=round(R/h)-1
        half=h/(2*scale)*np.array([[onsite[i,0],pot[2,i]],[pot[2,i],onsite[i,1]]])
        D=[]
        for left in [True,False]:
            sub=M[:2*i,:2*i] if left else M[2*i+2:,2*i+2:]
            end=slice(-2,None) if left else slice(0,2)
            v=np.zeros((sub.shape[0],2));v[end]=I
            e=edge[i if left else i+1]/scale
            D.append(half-e*I-e**2*splu(sub).solve(v)[end])
        yield R,D

def matching(x,p,g,h,o,mode_id,scale=1):
    rows=[]
    for kind,freq in [('complex',o),('real',o.real)]:
        for R,ds in schur(x,p,g,h,freq,[.5,2.,8.],scale):
            for factor in (.5,1.,2.):
                B=1j*factor*o.real/scale*np.eye(2)
                L,H=[np.linalg.solve(B-D,B+D) for D in ds]
                vals=np.linalg.eigvals(H@L)
                vals=sorted(vals,key=lambda z:abs(z-1))
                rows.append(dict(mode=names[mode_id],h=h,outer=x[-1],kind=kind,cut=R,scale=scale,
                    reference=factor,distance=abs(vals[0]-1),phase=np.angle(vals[0]),modulus=abs(vals[0]),
                    otherPhase=np.angle(vals[1]),otherModulus=abs(vals[1]),
                    innerUnitary=np.linalg.norm(L.conj().T@L-np.eye(2))))
    return rows

def analyze(job):
    p,g,h,R=job
    detail=p==target and g==k
    ref=detail and h==.005 and R==72
    x=np.arange(1,round(R/h)+1)*h
    F,u,V,H,N,A,hy=fields(background(p,g),np.log(x))
    lapse=A*np.sqrt(N);b=A*N
    T=u**2+(1-p/100)*hy**2/x**4
    q=rad.charge(F)
    U=2*np.sin(F)**2+(p/100*q*q+(1-p/100)*(q+H)**2)/x**2
    nullSlope=g*T+(1-N-g*(N*T+U))/(2*N)-1
    turns=np.where(np.diff(np.sign(nullSlope))!=0)[0]
    travel=cumulative_trapezoid(1/b,x,initial=0)+h/b[0]
    common=dict(s=p/100,kappa=g,h=h,outer=R)
    geom=dict(**common,center=lapse[0],minN=min(N),maxNullSlope=max(nullSlope),
              circular='|'.join(str(round(x[j],6)) for j in turns),delay32=travel[round(32/h)-1])
    out=[];profiles=[];returns=[];transport=[]
    for i,name in enumerate(names):
        r,Y,o=mode(p,g,i,h,R)
        assert np.allclose(x,r)
        kinetic=(abs(Y[:,0])**2+(1-p/100)*abs(Y[:,1])**2)*x**2/b
        local=o.real/lapse
        for radius in (2,8,16,32,48,72):
            if radius>R:continue
            n=round(radius/h)
            weight=kinetic[:n].copy();weight[-1]*=.5
            weight/=sum(weight)
            cdf=weight.cumsum()
            mean=weight@local[:n]
            order=np.argsort(local[:n])
            a,m,z=np.interp([.1,.5,.9],np.cumsum(weight[order]),local[:n][order])
            out.append(dict(**common,mode=name,omega=o.real,gamma=-o.imag,aperture=radius,
                       medianRadius=np.interp(.5,cdf,x[:n]),mean=mean,p10=a,p50=m,p90=z))
        phase=np.unwrap(np.angle(Y[:,0]))
        if ref:
            for j in np.unique(np.r_[0,np.arange(4,len(x),5)]):
                profiles.append(dict(mode=name,r=x[j],clock=lapse[j],speed=b[j],properOmega=local[j],
                    properDecay=-o.imag/lapse[j],weight=kinetic[j]/np.trapezoid(kinetic,x),
                    windingPhase=phase[j]-phase[0],nullTime=travel[j],nullSlope=nullSlope[j]))
        if detail:
            for start,end in [(.5,2),(2,8),(8,16),(16,32),(32,48)]:
                a=round(start/h)-1;d=round(end/h)-1
                optical=travel[d]-travel[a];spatial=phase[d]-phase[a]
                transport.append(dict(**common,mode=name,start=start,end=end,lightTime=optical,
                    phase=spatial,alongNull=spatial-o.real*optical,
                    minRelativeAmplitude=min(abs(Y[a:d+1,0]))/max(abs(Y[:,0]))))
            if ref or (h==.01 and R==48):
                returns+=matching(x,p,g,h,o,i)
                if ref:returns+=matching(x,p,g,h,o,i,3.7)
    return [out,profiles,returns,transport,[geom]]
if __name__=='__main__':
    jobs=[(p,k,.005,72) for p in (target,23.7023,23.6,23.8,23.9,24,25,26)]
    jobs+=[(target,k,h,R) for h,R in [(.01,48),(.005,48),(.0025,72)]]
    jobs+=[(23.7023,g,.005,72) for g in (.1898,.1902)]
    with ProcessPoolExecutor(4) as pool:
        results=list(pool.map(analyze,jobs))
    for j,key in enumerate(['frequencies','profiles','returns','paths','geometry']):
        write(key,[row for result in results for row in result[j]])
