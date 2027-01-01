"""Phase 307. Local modular identities and independent dynamical completions."""
import csv
from pathlib import Path
import numpy as np
from scipy.linalg import block_diag, expm, eigvalsh
from phase282core import solve, assess

OUT = Path(__file__).resolve().parents[1] / 'data' / 'phase307'
OUT.mkdir(exist_ok=True, parents=True)


def save(name, rows):
    with (OUT / (name+'.csv')).open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


X = np.array([[0,1],[1,0]])
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
gamma = np.array([np.kron(X,np.eye(2)), np.kron(Y,np.eye(2)),
                  np.kron(Z,X), np.kron(Z,Y)])


def generator(rho):
    w, v = np.linalg.eigh(rho)
    return (v * -np.log(w)) @ v.conj().T


def local():
    rng = np.random.default_rng(307)
    rows = []
    for q in (.05,.2,.5,.8,.97):
        b = np.arctanh(q)
        gap = 2*b
        for p in (.5,1.):
            C = p*q*b
            errors = []
            for _ in range(32):
                u, e, h, _ = np.linalg.qr(rng.normal(size=(4,4)))[0].T

                def op(v, tangent=False):
                    a = np.einsum('i,ijk->jk',v,gamma)
                    return block_diag(a, a if p==1 else (0*a if tangent else gamma[0]))

                def state(v):
                    return (np.eye(8)+q*op(v))/8

                rho = state(u)
                K = generator(rho)
                T, H = op(e,True), op(h,True)
                angle = rng.uniform(.2,np.pi)
                D = np.trace(rho@(generator(state(u*np.cos(angle)+e*np.sin(angle)))-K)).real
                link = D/(1-np.cos(angle))
                time = rng.uniform(0,8)/gap
                R = expm(1j*time*K)
                evolved = R@T@R.conj().T
                # Spectral weights for upward transitions of the generalized force.
                E, V = np.linalg.eigh(K)
                F = V.conj().T@(b*T)@V
                d = E[None,:]-E[:,None]
                up = d>gap/2
                weights = ((np.exp(-E)[:,None]-np.exp(-E)[None,:])*abs(F)**2)[up]
                freq = d[up]
                static = sum(2*weights/freq)
                inertia = sum(2*weights/freq**3)
                contact = b*np.trace(rho@op(u,True)).real
                z = (.71+.08j)*gap
                chi = sum(2*weights*freq/(freq**2-z**2))
                errors.extend([
                    np.linalg.norm(K+b*op(u)-np.log(8/np.sqrt(1-q*q))*np.eye(8)),
                    np.linalg.norm(R@rho@R.conj().T-rho),
                    np.linalg.norm(evolved-T*np.cos(gap*time)+1j*op(u)@T*np.sin(gap*time)),
                    abs(np.trace(rho@evolved@T)-p*(np.cos(gap*time)-1j*q*np.sin(gap*time))),
                    abs(np.trace(rho@(evolved@H-H@evolved))),
                    abs(link-C), abs(contact-static), abs(static-C),
                    abs(inertia*gap**2-link), abs(chi-C/(1-(z/gap)**2))])
            assert max(errors)<1e-10
            S = np.trace(rho@K).real
            rows.append(dict(q=q,p=p,entropy=S,saturatedAreaOverG=4*S,gap=gap,
                             link=link,static=static,inertia=inertia,
                             speed=np.sqrt(link/inertia),maxError=max(errors)))
    save('response',rows)
    return rows


def step():
    # Sudden rotation of both blocks. Evolve the old state under the new K.
    q, angle = .5, .15
    b = np.arctanh(q)
    a, t = [block_diag(g,g) for g in gamma[:2]]
    rho = (np.eye(8)+q*a)/8
    K = generator((np.eye(8)+q*(a*np.cos(angle)+t*np.sin(angle)))/8)
    force = b*(t*np.cos(angle)-a*np.sin(angle))
    rows = []
    for time in np.linspace(0,12,241):
        R = expm(-1j*K*time)
        torque = np.trace(R@rho@R.conj().T@force).real
        exact = -q*b*np.sin(angle)*np.cos(2*b*time)
        assert abs(torque-exact)<1e-10
        rows.append(dict(time=time,torque=torque,exact=exact))
    save('step',rows)
    return rows


def lattice():
    gap = 2*np.arctanh(.5)
    rows = []
    for J,r in [(1,0),(1,1),(4,1),(1,3)]:
        for k in np.r_[.0001,.001,np.linspace(.01,np.pi,180)]:
            x = J*4*np.sin(k/2)**2
            if r:
                w2 = eigvalsh([[1+x,-1],[-1,1]],np.diag([r,1]))
                assert min(w2)>0
                low, high = gap*np.sqrt(w2)
            else:
                low, high = gap*np.sqrt(x/(1+x)), ''
            speed = gap*np.sqrt(J/(1+r))
            assert abs((x-r*(low/gap)**2)*(1-(low/gap)**2)-(low/gap)**2)<1e-11
            if k<=.001:
                assert abs(low/k/speed-1)<.001
            rows.append(dict(J=J,r=r,k=k,low=low,high=high,slope=speed,phaseSpeed=low/k))
    save('dispersion',rows)
    # Impulse response of the auxiliary constraint on a periodic chain.
    n = 64
    A = np.roll(np.eye(n),1,axis=0)
    impulse = np.linalg.solve(3*np.eye(n)-A-A.T,np.eye(n)[0])
    assert impulse[10]>1e-6 and abs(sum(impulse)-1)<1e-12
    save('impulse',[dict(site=i,response=y) for i,y in enumerate(impulse)])
    return rows


def cores():
    rows = []
    for lo,hi,tol in [(1e-4,40,2e-7),(5e-5,80,1e-8)]:
        sol = None
        for s in (1.,.75,.5,.2375):
            sol = solve(s,lo,hi,tol,sol)
            row,_ = assess(sol,s,lo,hi)
            source = np.sqrt([s,1-s])
            residue = source@np.diag([1,0])@source
            assert abs(source@source-1)<1e-14 and abs(residue-4*np.pi*row['alphaModel'])<1e-14
            rows.append(row)
    for a,b in zip(rows[:4],rows[4:]):
        assert all(abs(a[k]/b[k]-1)<1e-4 for k in ('half','energy'))
    save('cores',rows)


def plot(step_rows, modes):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, (a,b) = plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    a.plot([x['time'] for x in step_rows],[x['exact'] for x in step_rows],color='#126d72')
    a.scatter([x['time'] for x in step_rows[::10]],[x['torque'] for x in step_rows[::10]],
              s=18,color='#ba491e',label='Matrix evolution',zorder=3)
    a.set(title='Torque after a 0.15 rad step',xlabel='Modular time',ylabel='Generalised force')
    for (j,r),color in zip([(1,0),(1,1),(4,1),(1,3)],['#58607e','#126d72','#ba491e','#875396']):
        part = [x for x in modes if (x['J'],x['r'])==(j,r)]
        b.plot([x['k'] for x in part],[x['phaseSpeed'] for x in part],
               color=color,label=f'J = {j}, r = {r}',ls='--' if r==0 else '-')
    b.set(title='Same site, different propagation',xlabel='Wave number (radians per site)',
          ylabel='Low branch phase speed',ylim=(0,1.65))
    for ax in (a,b):
        ax.spines[['top','right']].set_visible(False)
        ax.grid(alpha=.15)
        ax.legend(frameon=False,fontsize=9,loc='upper right',ncol=2,bbox_to_anchor=(1,1.0) if ax==b else (1,-.18))
    fig.savefig(OUT/'modular.png',dpi=165)


if __name__=='__main__':
    response = local()
    print('Max error',max(row['maxError'] for row in response))
    plot(step(),lattice())
    cores()
    print('Phase 307 checks passed')
