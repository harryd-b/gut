"""Run from the root after Phase 298."""
from phase299 import setup, evolve, save, np, K, j0

def green(z,g,h):
    tau=np.arange(len(g))[::-1,None]
    dist=np.rint(abs(z-8)/h)[None,:]*2
    arg=np.sqrt(np.maximum(tau**2-dist**2,0))*h/2
    kernel=j0(K*arg)*((tau>dist)+.5*(tau==dist))
    kernel[-1]=0
    return (g*kernel).sum()*h*h/4

def dynamics():
    hist,tests,waves=[],[],[]
    speeds=[-.04,-.02,0,.02,.04]
    for h in (.2,.1,.05):
        base=evolve(9,h,False,0,speeds,free=True)[0]
        for warp in (False,True):
            for L in (40,9,11):
                if h==.05 and L==11:
                    continue
                y,z,q,path,g,p,b=evolve(L,h,warp,0,speeds,record=True)
                hist.extend(path)
                if L==40:
                    direct=q[2]
                offset=(len(direct)-len(z))//2
                a=direct[offset:offset+len(z)]
                r=q[2]-a
                region=abs(z)<=6
                cross=2*(a*r)[region].sum()/(a*a)[region].sum()
                if h==.1:
                    waves.extend(dict(L=L,warp=int(warp),z=t,direct=x,returned=w,total=x+w)
                                 for t,x,w in zip(z[region],a[region],r[region]))
                group=path[::5]
                last=path[-5:]
                ref=green(z,g,h) if not warp and L==40 else np.nan
                precursor=max(abs(p[np.arange(len(p))*h/2<=1.5]))/max(abs(p))
                row=dict(L=L,warp=int(warp),h=h,bmin=min(b),spread=y[-1,2]/.04,
                    freeSpread=base[-1,2]/.04,shiftC=y[-1,0]-base[-1,0],shiftD=y[2,1]-base[2,1],
                    phaseMismatch=abs(last[0]['phase']-last[-1]['phase']),gradientSpeed=last[-1]['phaseSpeed'],
                    cross=cross,returnRatio=np.linalg.norm(r[region])/np.linalg.norm(a[region]),
                    energyDrift=max(abs(t['total']-group[0]['total']) for t in group),
                    workError=max(abs(t['waveEnergy']-t['work']) for t in group)/group[-1]['waveEnergy'],
                    momentumDrift=max(abs(t['totalP']-group[0]['totalP']) for t in group),
                    endWaveP=group[-1]['waveP'],probe=p[-1],green=ref,precursor=precursor)
                print(L,h,warp,cross,row['shiftD'],row['workError'],flush=True)
                tests.append(row)
                assert row['energyDrift']<1e-9 and row['workError']<1e-4
                if np.isfinite(ref):
                    assert abs(ref/p[-1]-1)<.01
        save('checks',tests)
        save('paths',hist)
        if waves:
            save('waves',waves)

def ensemble():
    rows=[]
    for h in (.2,.1):
        x=np.linspace(-2,2,33 if h==.2 else 65)
        for warp in (False,True):
            for L in (9,11,40):
                # Before any return the flat solution translates freely.
                shift=evolve(L,h,warp,x,0,displacement=True)[0][:,0]
                y=x+shift
                assert np.all(np.diff(y)>0)
                density=1/(1+np.diff(shift)/np.diff(x))
                print(h,warp,L,np.ptp(density),flush=True)
                rows.extend(dict(h=h,L=L,warp=int(warp),initial=t,final=u,density=v)
                            for t,u,v in zip((x[1:]+x[:-1])/2,(y[1:]+y[:-1])/2,density))
                save('density',rows)

if __name__=='__main__':
    setup()
    dynamics()
    ensemble()
