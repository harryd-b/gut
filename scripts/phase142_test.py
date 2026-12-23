"""Run with the Phase 141 solver cache, an output directory, then shape names."""
import csv
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from phase126_shapes import shapes,polygon
from phase125_generate import basis
from phase126_fem import mesh
from phase142_field import Field,ray

S = np.arange(17)/4


def direction(a,n):
    x = np.r_[0j,a.b[0]/(a.c[0]+1),a.z[[0,2]]/(1+np.sqrt(1-abs(a.z[[0,2]])**2))]
    v = np.exp(2j*np.pi*np.arange(n)/n)
    base = a.sample(x,slice(4))
    # Approach the midpoint in the interior of both identified copies.
    y = a.b[4]/(a.c[4]+1)
    rot = (a.c[0]+a.b[0]*y.conjugate())/(a.c[0]+a.b[0].conjugate()*y)
    limiting = a.sample(np.array([x[1],y])*(1-1e-9),slice(4))
    assert max(abs(limiting[0]-rot*limiting[1]))<1e-6
    rows = []
    for s in S:
        vals = a.observe(x[:,None],v,s,slice(4)).reshape(4,n,4)
        if s==0:
            assert abs(vals[:,:n//2]+vals[:,n//2:]).max()<1e-10
        target = base/np.cosh(s/2)**2
        prev = None
        for step in (4,2,1):
            band = 2*np.mean(vals[:,::step]*v[None,::step,None],axis=1)
            err = abs(band-target)/np.sqrt(2)/a.rms
            delta = abs(band-prev)/np.sqrt(2)/a.rms if prev is not None else err*0
            c = np.vdot(base,band).real/np.vdot(base,base).real
            rows.append([s,n//step,c,*err.max(axis=0),delta.max()])
            prev = band
    return rows


def periods(a,depth):
    words = {'a':[0],'b':[1],'c':[2],'d':[3],'reverse':[4],'twice':[0,0],
             'match':[0,0,1,4,5],'match3':[0,0,0,1,4,4,5],
             'separating':[0,1,4,5],'tie':[0,0,1,4,1,1],'tieR':[1,1,4,1,0,0]}
    for label,word in words.items():
        h = np.eye(2,dtype=complex)
        for i in word:
            h = h @ np.array([[a.c[i],a.b[i]],[a.b[i].conjugate(),a.c[i]]])
        if h[0,0].real<0:
            h = -h
        # The two fixed points determine a diameter in a centred frame.
        w,b = h[0]
        L = 2*np.arccosh(w.real)
        t = 1j*w.imag/b.conjugate()
        x = t/(1+np.sqrt(1-abs(t)**2))
        u = b/abs(b)
        end,_ = ray(x,u,L)
        assert abs(end-(w*x+b)/(b.conjugate()*x+w.conjugate()))<1e-9
        target = np.vstack([np.eye(4),-np.eye(4)])[word].sum(0)@np.linalg.inv(basis()[0].T)
        for count in (1024,2048):
            # Centre the segment to avoid crowding at the ideal boundary.
            s = ((np.arange(count)+.5)/count-.5)*L
            total = a.observe(x,u,s).mean(axis=0)*L
            yield [label,count,L,*target,*total,max(abs(total[:4]-target)),max(abs(total[4:]))]


def control(a, d, level, n):
    z,f,_ = mesh(polygon(d)[0],level)
    u = z[f]
    v = np.roll(u,-1,axis=1)
    # Hyperboloid barycentre and exact hyperbolic triangle area.
    t = 1/(1-abs(u)**2)
    space = (2*u*t).sum(1)
    time = ((1+abs(u)**2)*t).sum(1)
    x = space/(time+np.sqrt(time*time-abs(space)**2))
    w = abs(2*np.angle(1-u.conj()*v).sum(axis=1))
    assert abs(sum(w)-4*np.pi)<1e-9
    w /= sum(w)
    start = a.sample(x,slice(4,None))
    phi = np.exp(2j*np.pi*np.arange(n)/n)
    ref = []
    for lam in a.lam:
        h = 1e-6
        sol = solve_ivp(lambda s,y:[y[1],-lam*y[0]-y[1]/np.tanh(s)],(h,4),
                        [1-lam*h*h/4,-lam*h/2],t_eval=S[1:],rtol=1e-11,atol=1e-13)
        ref.append(np.r_[1,2*(sol.y[0]+sol.y[1]/(lam*np.tanh(S[1:])))])
    for s,exact in zip(S,np.array(ref).T):
        obs = np.vstack([a.observe(y[:,None],phi,s,slice(4,None))
                         for y in np.array_split(x,len(x)//32)]).reshape(len(x),n,3)
        prod = obs*(start[:,None,:]*phi.conj()[None,:,None]).real
        prev = None
        for step in (4,2,1):
            cor = (w @ prod[:,::step].mean(1))*8*np.pi/a.lam
            change = 0 if prev is None else max(abs(cor-prev))
            yield [level,s,n//step,*exact,*cor,max(abs(cor-exact)),change]
            prev = cor


def write(folder,name,kind,header,rows):
    with open(folder/(name+'_'+kind+'.csv'),'w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(('depth '+header).split())
        writer.writerows(rows)


def run(cache,folder,name,d):
    extra = name in ('O','A+20','B-20')
    dr,pr,cr = [],[],[]
    last = np.inf
    for depth in (5,6,7):
        a = Field(name,d,depth,cache,extra)
        n = 2048 if depth==7 else 1024
        rows = direction(a,n)
        dr.extend([[depth,a.gram_error,a.seam,*r] for r in rows])
        write(folder,name,'direction','gram_error seam s angles response err1 err2 err3 err4 change',dr)
        err = max(max(r[3:7]) for r in rows if r[1]==n)
        change = max(r[-1] for r in rows if r[1]==n)
        ok = err<.02 and change<.005 and (err<last or err<.005)
        last = err
        print(name,depth,'direction',err,change,'gram',a.gram_error,flush=True)
        if extra:
            per = list(periods(a,depth))
            pr.extend([[depth,*r] for r in per])
            write(folder,name,'periods','word count length p1 p2 p3 p4 h1 h2 h3 h4 df1 df2 df3 errH errDF',pr)
            pe = max(max(r[-2:]) for r in per if r[1]==2048)
            print(name,depth,'periods',pe,flush=True)
            ok &= pe<.02
            for level in (1,2,3):
                ctr = list(control(a,d,level,n))
                cr.extend([[depth,*r] for r in ctr])
                write(folder,name,'control','space s angles t1 t2 t3 c1 c2 c3 error change',cr)
                fine = np.array([r for r in ctr if r[2]==n])
                ce,ca = fine[:,-2:].max(axis=0)
                spatial = abs(fine[:,6:9]-old).max() if level>1 else np.inf
                print(name,depth,level,'control',ce,ca,spatial,flush=True)
                old = fine[:,6:9]
                if spatial<.005:
                    break
            ok &= ce<.02 and ca<.005 and spatial<.005
        if depth>=6 and ok:
            break
    print(name,'passed',ok,flush=True)


if __name__ == '__main__':
    folder = Path(sys.argv[2])
    folder.mkdir(exist_ok=True,parents=True)
    for name,d in shapes():
        if name in sys.argv[3:] or 'all' in sys.argv[3:]:
            run(Path(sys.argv[1]),folder,name,d)
