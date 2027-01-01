"""Phase 340. Constrained radial ground-state clocks and mechanical response."""
import numpy as np
from scipy.linalg import eig_banded, solveh_banded
from phase333 import neutral, qp, charge, save, out as prior

out = prior.parent/'phase340'
out.mkdir(exist_ok=True)
axes = np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
labels = ['visible','hidden','vector']
times = np.linspace(0,4,401)


def matrices(sol,k,outer,n,decouple=False):
    # Same second variation as Phase 333 with Phase 284 kinetic weights.
    y,dy = np.linspace(np.log(.005),np.log(outer),n+1,retstep=True)
    mid = (y[:-1]+y[1:])/2
    r = np.exp(mid)
    F,u,H,v,V,h,C,a = sol.sol(mid)
    A,N = np.exp(a),1-C
    T = F+3*H
    w = (qp(T)**2-2*np.sin(2*T)*(charge(T)+h)/np.pi)/r**2
    I = np.eye(6)
    B = (I[:3]+I[3:])/2
    D = (I[3:]-I[:3])/dy
    D[2] += 2*B[2]
    d = B[0]+B[1]
    form = N[:,None,None]*(D.T@D)
    for i,weight in enumerate([2*np.cos(2*F),2*np.cos(2*H),r*r]):
        form += weight[:,None,None]*np.outer(B[i],B[i])
    form += w[:,None,None]*np.outer(d,d)
    form += qp(T)[:,None,None]*(np.outer(d,B[2])+np.outer(B[2],d))
    background = np.column_stack((u,3*v,-r*V/(A*N)))
    X,Y = background@B,background@D
    form -= (2*k*N)[:,None,None]*(X[:,:,None]*Y[:,None,:]+Y[:,:,None]*X[:,None,:])
    form *= (r*A*dy)[:,None,None]
    if decouple:
        form *= np.tile(np.eye(3),(2,2))
    band = np.zeros((6,3*(n+1)))
    for i in range(6):
        for j in range(i+1):
            band[i-j,j:j+3*n:3] += form[:,i,j]
    band = band[:,3:-3].copy()
    y = y[1:-1]
    C,a = sol.sol(y)[-2:]
    lapse = np.exp(a)*np.sqrt(1-C)
    volume = np.exp(3*y)*dy/np.sqrt(1-C)
    # Absorb the common action prefactor by a single field rescaling.
    kinetic = np.repeat(volume/lapse,3)
    for i in range(6):
        band[i,len(kinetic)-i:] = 0
        band[i,:len(kinetic)-i] /= np.sqrt(kinetic[i:]*kinetic[:len(kinetic)-i])
    return y,lapse,volume,band


def rates(X,P):
    # Quadratic modular generator of a restricted state with no Q-P cross block.
    x,W = np.linalg.eigh(X)
    root = (W*np.sqrt(x))@W.T
    d,U = np.linalg.eigh(root@P@root)
    assert min(d)>.25
    nu = np.sqrt(d)
    gap = 2*np.arctanh(.5/nu)
    norm = (root@U)**2
    rms = np.sqrt((norm@gap**2)/np.diag(X))
    pp = (root@U*(gap/nu))@(root@U).T
    return rms,np.diag(pp),nu


def packets(y,volume,r,width):
    # Orthonormal packet in the proper volume measure.
    a = np.exp(-.5*((y-np.log(r))/width)**2)*np.sqrt(volume)
    a /= np.linalg.norm(a)
    return np.kron(a[:,None],np.eye(3))@axes.T


def measure(grid,w,V,r,width,scale=1.,occupation=0.):
    y,lapse,volume,band = grid
    packet = packets(y,volume,r,width)
    local = np.repeat(lapse*scale,3)[:,None]
    drive = packet*np.sqrt(local)
    Q = V.T@drive
    P = V.T@(packet/np.sqrt(local))
    freq = w*scale
    np.testing.assert_allclose(Q.T@P,np.eye(3),atol=1e-10)
    cov = .5+occupation
    X = (Q.T*(cov/freq))@Q
    Y = (P.T*(cov*freq))@P
    joint,pp,nu = rates(X,Y)
    sing = np.sqrt(np.diag(X)*np.diag(Y))
    gap = 2*np.arctanh(.5/sing)
    mmod = sing/(gap*np.diag(X))
    physical = np.sqrt((Q**2).T@(cov*freq)/np.diag(X))
    chi = (Q**2).T@(1/freq**2)
    slow = ((Q**2).T@(1/freq**4))/chi**2
    impulse = 1/(Q**2).sum(0)
    np.testing.assert_allclose(1/impulse,(drive**2).sum(0),rtol=1e-10)
    inv = solveh_banded(band,drive,lower=True)/scale**2
    np.testing.assert_allclose(np.sum(drive*inv,0),chi,rtol=2e-6)
    np.testing.assert_allclose(np.sum(inv**2,0)/chi**2,slow,rtol=2e-5)
    assert np.all(slow>=impulse-1e-9)
    # Primary kick and secondary readout in the original channel basis.
    B = Q@axes
    signal = np.sin(np.outer(times,freq))@((B[:,0]*B[:,1])/freq)
    rows = [[labels[i],sing[i],gap[i],joint[i],physical[i],mmod[i],1/pp[i],
             impulse[i],slow[i],chi[i],X[i,i],Y[i,i]] for i in range(3)]
    return rows,signal,nu


def run():
    data,checks,controls,kicks = [],[],[],[]
    for k,sol in neutral(5e-5,80,5e-8):
        for outer,n,off in [(40,300,False),(40,600,False),(80,646,False),(40,300,True)]:
            grid = matrices(sol,k,outer,n,off)
            vals,V = eig_banded(grid[-1],lower=True)
            assert vals[0]>0
            w = np.sqrt(vals)
            for r,width in [(.2,.25),(.4,.25),(.8,.25),(.4,.18),(.4,.35)]:
                if off and (r,width)!=(.4,.25):
                    continue
                rows,signal,nu = measure(grid,w,V,r,width)
                key = [k,outer,n,int(off),r,width]
                point = sol.sol(np.log(r))
                lapse = np.exp(point[-1])*np.sqrt(1-point[-2])
                data.extend([*key,lapse,*row] for row in rows)
                checks.append([*key,w[0],min(nu),max(abs(signal))])
                if off:
                    assert max(abs(signal))<1e-7
                if (r,width)==(.4,.25):
                    kicks.extend([*key,t,s] for t,s in zip(times,signal))
                    if not k and outer==40 and n==300 and not off:
                        for scale,occ in [(1.,0),(.7,0),(.4,0),(1.,.1)]:
                            ctrl = measure(grid,w,V,r,width,scale,occ)[0]
                            controls.extend([scale,occ,*row] for row in ctrl)
                            for a,b in zip(rows,ctrl):
                                if not occ:
                                    np.testing.assert_allclose(a[1:4],b[1:4],rtol=1e-10)
                                    np.testing.assert_allclose(a[4]*scale,b[4],rtol=1e-10)
                                np.testing.assert_allclose(np.array(a[7:9])/scale,b[7:9],rtol=1e-10)
            print(k,outer,n,off,w[0],flush=True)
    key = 'gravity outer cells off radius width '
    cols = 'probe nu gap triple_rms physical_rms modular_inertia triple_inertia impulse_inertia slow_inertia static_chi X P'
    save(out,'response',key+'lapse '+cols,data)
    save(out,'checks',key+'minimum_frequency min_symplectic peak_transfer',checks)
    save(out,'controls','scale occupation '+cols,controls)
    save(out,'kicks',key+'time response',kicks)


def long_range():
    from scipy.integrate import simpson
    stress,infrared = [],[]
    for k,sol in neutral(5e-5,320,5e-8):
        if not k:
            for R in [20,40,80,160,320]:
                y = np.linspace(np.log(5e-5),np.log(R),16001)
                r = np.exp(y)
                F,u,H,v,V,h = sol.sol(y)[:6]
                energy = np.array([u*u+9*v*v+2*np.sin(F)**2+18*np.sin(H)**2,
                                   (charge(F+3*H)+h)**2/r**2,(r*V)**2])
                parts = simpson(energy*r,x=y,axis=1)/(8*np.pi)
                mass = sum(parts)
                trace = parts@[-1,1,3]
                stress.append([R,*parts,mass,trace,mass+trace/3,mass+trace])
            assert abs(trace)<1e-8
        for R in [40,80,160,320]:
            n = round(1200*np.log(R/.005)/np.log(40/.005))
            y,N,vol,D = matrices(sol,k,R,n)
            packet = packets(y,vol,.4,.25)
            drive = packet*np.sqrt(np.repeat(N,3))[:,None]
            inv = solveh_banded(D,drive,lower=True)
            chi = (drive*inv).sum(0)
            slow = (inv**2).sum(0)/chi**2
            infrared.extend([k,R,n,label,x,m] for label,x,m in zip(labels,chi,slow))
    save(out,'stress','outer gradient electric proca mass trace boost_inertia weak_weight',stress)
    save(out,'exterior','gravity outer cells probe static_chi slow_inertia',infrared)


def report():
    import matplotlib.pyplot as plt
    read = lambda name: np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    data = read('response')
    choice = data[(data['cells']==646)&(data['radius']==.4)&(data['width']==.25)]
    summary = []
    for label in labels:
        a = choice[choice['probe']==label]
        for x in a:
            summary.append([x['gravity'],label,x['lapse'],1/x['impulse_inertia'],
                            *[x[key]/a[0][key] for key in ('gap','physical_rms','modular_inertia','slow_inertia')]])
    save(out,'ratios','gravity probe point_lapse mean_lapse gap physical_rms modular_inertia slow_inertia',summary)
    drift = []
    for key in ['gap','physical_rms','modular_inertia','impulse_inertia','slow_inertia','static_chi']:
        a,b,c = [data[(data['cells']==n)&(data['off']==0)][key] for n in (300,600,646)]
        drift.append([key,max(abs(a/b-1)),max(abs(b/c-1))])
    save(out,'convergence','diagnostic mesh outer',drift)
    fig,ax = plt.subplots(1,2,figsize=(10,4.3))
    c = read('controls')
    c = c[(c['probe']=='visible')&(c['occupation']==0)]
    for key,label,color in [('physical_rms','Physical frequency','#006863'),('gap','Modular gap','#ac4823'),
                            ('impulse_inertia','Impulse inertia','#524292')]:
        ax[0].plot(c['scale'],c[key]/c[0][key],'o-',label=label,color=color)
    ax[0].set(xlabel='Uniform lapse multiplier',ylabel='Ratio to baseline',title='Uniform time rescaling')
    for probe,color in zip(labels,['#006863','#ac4823','#524292']):
        a = choice[choice['probe']==probe]
        ax[1].plot(a['gravity'],a['gap']/a[0]['gap'],'o-',label=probe.capitalize(),color=color)
    ax[1].plot(a['gravity'],a['lapse'],'k--',label='Metric lapse')
    ax[1].set(xlabel='Gravity parameter',ylabel='Ratio to flat value',title='Modular gaps at radius 0.4',xticks=[0,.05,.1])
    for a in ax:
        a.grid(axis='y',color='#e4e6eb')
        a.spines[['top','right']].set_visible(False)
        a.legend(frameon=False,fontsize=9)
    fig.tight_layout(pad=1.5)
    fig.savefig(out/'inertia.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    run()
    long_range()
    report()
