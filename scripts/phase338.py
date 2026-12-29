"""State, modular spectrum and reference-flow tests for the neutral core."""
import numpy as np
from scipy.linalg import block_diag
from phase332 import patterns, gamma, A
from phase333 import neutral, solve, step, save, out as prior

out = prior.parent/'phase338'
out.mkdir(exist_ok=True)
S = patterns()[:,1:]
signs = np.sign(S.T@S[:,0])
radii = np.unique(np.r_[np.geomspace(.1,2.,31),.2,.4,.8,1.6])
window = np.isin(radii,np.geomspace(.1,2.,31))
configs = [(.5,0.),(.5,.025),(.5,.06),(.3,.025),(.7,.025)]


def blocks(theta,q,t,site=True):
    unit = np.cos(theta)[:,None,None]*gamma[0]+np.sin(theta)[:,None,None]*gamma[1]
    tangent = -np.sin(theta)[:,None,None]*gamma[0]+np.cos(theta)[:,None,None]*gamma[1]
    size = 4*len(theta)
    rho = np.eye(size)+q*block_diag(*unit)
    if site:
        rho += t*np.kron(A,np.eye(4))
    return rho/size,tangent


def state(f,q,t):
    rho,tan = blocks(S@f,q,t)
    p,V = np.linalg.eigh(rho)
    assert p.min()>0 and abs(p.sum()-1)<1e-12
    k = -np.log(p)
    K = (V*k)@V.conj().T
    assert np.linalg.norm(K@rho-rho@K)<1e-12
    return rho,tan,p,V,k,K


def spectrum(st):
    rho,tan,p,V,k,K = st
    # Site matrix elements in the modular basis. The ten angle tangents are
    # signed sums of the twelve local operators, not independent site clocks.
    local = V.reshape(12,4,48)
    b = np.einsum('iam,iab,ibn->imn',local.conj(),tan,local,optimize=True)
    ops = (S.T@b.reshape(12,-1)).reshape(10,48,48)
    gap = abs(k[:,None]-k[None,:]).ravel()
    weight = (abs(ops)**2*((p[:,None]+p[None,:])/2)).reshape(10,-1)
    np.testing.assert_allclose(weight.sum(1),1,atol=1e-11)
    rms = np.sqrt(weight@(gap**2))
    freq,idx = np.unique(np.round(gap,10),return_inverse=True)
    lines = np.array([np.bincount(idx,weights=w) for w in weight])
    keep = (freq>0)&(lines.max(0)>1e-11)
    return rms,freq[keep],lines[:,keep]


def harmonic(freq,weight):
    # Anchor the largest positive line at harmonic 1..12 and check all lines
    # of non-negligible total strength. Zero multiples are excluded.
    mask = weight>1e-6
    f,w = freq[mask],weight[mask]
    fundamental = f[np.argmax(w)]/np.arange(1,13)
    multiples = np.clip(np.rint(f[None,:]/fundamental[:,None]),1,12)
    residual = np.sqrt(((f-multiples*fundamental[:,None])**2@w)/(f**2@w))
    return min(residual),sum(mask)


def profiles():
    lo,hi,tol = 5e-5,80,5e-8
    bare = solve(0.,lo,hi,tol)
    table = np.genfromtxt(prior.parent/'phase337'/'profile.csv',delimiter=',',names=True)
    for gravity,core in neutral(lo,hi,tol):
        bare = step(0.,gravity,lo,hi,tol,bare)
        sets = []
        for sol in (bare,core):
            y = np.log(radii)
            a = sol.sol(y)
            f = np.zeros((len(y),10))
            f[:,0] = a[0]
            if sol is core:
                f[:,1:] = a[2,:,None]*signs[1:]
                if gravity==0:
                    # Phase 337 radial projections in the small-angle branch.
                    from scipy.interpolate import CubicSpline
                    vals = np.column_stack([table['primary']]+[
                        np.arcsin(table['X'+str(i)])*signs[i-1] for i in range(2,11)])
                    f = CubicSpline(np.log(table['radius']),vals)(y)
            sets.append((f,np.exp(a[-1])*np.sqrt(1-a[-2])))
        yield gravity,sets


def clocks():
    summaries,shells,spectra,checks = [],[],[],[]
    for gravity,sets in profiles():
        for q,t in configs:
            if gravity and (q!=.5 or t==.06):
                continue
            means = []
            for name,(profile,lapse) in zip(('isolated','combined'),sets):
                rates = []
                for r,f,N in zip(radii,profile,lapse):
                    st = state(f,q,t)
                    rms,freq,lines = spectrum(st)
                    if not t:
                        np.testing.assert_allclose(rms,2*np.arctanh(q),atol=1e-12)
                    rates.append(rms)
                    if r in (.2,.4,.8,1.6):
                        residual,n = harmonic(freq,lines.mean(0))
                        shells.append([gravity,q,t,name,r,N,st[2].min(),rms[0],
                                       rms.min(),rms.max(),n,residual])
                    if r==.4 and not gravity:
                        for omega,weights in zip(freq,lines.T):
                            spectra.append([q,t,name,omega,*weights])
                        K = st[-1]
                        checks.append([q,t,name,np.linalg.norm(K),np.linalg.norm(K@st[0]-st[0]@K),
                                       np.linalg.norm(K[:4,4:]),np.linalg.matrix_rank(S)])
                rates = np.array(rates)
                cv = lambda z: z.std()/z.mean()
                raw = rates[window]
                corrected = raw*lapse[window,None]
                means.append([rates[radii==.4,0][0],raw[:,0].mean(),corrected[:,0].mean(),
                              cv(raw),cv(corrected),np.mean(raw.std(1)/raw.mean(1)),
                              cv(raw/lapse[window,None])])
            a,b = np.array(means)
            summaries.append([gravity,q,t,*a,*b,*(b[:3]/a[:3])])
    fields = ['shell','average','redshift','cv','redshift_cv','within_cv','inverse_cv']
    save(out,'clocks','gravity q hop '+' '.join(label+'_'+key for label in ('bare','combined')
         for key in fields)+' shell_ratio average_ratio redshift_ratio',summaries)
    save(out,'shells','gravity q hop state radius lapse least_probability primary minimum maximum lines residual',shells)
    save(out,'lines','q hop state frequency '+' '.join('X'+str(i) for i in range(1,11)),spectra)
    save(out,'generators','q hop state norm stationary_error offsite_norm rank',checks)


def alias_control():
    from scipy.integrate import simpson
    sol = next(neutral(5e-5,80,5e-8))[1]
    y = np.linspace(np.log(5e-5),np.log(80),12001)
    F,u,H,v = sol.sol(y)[:4]
    T = F+3*H
    excess = ((u+3*v)**2-u**2-9*v**2+
              2*(np.sin(T)**2-np.sin(F)**2-9*np.sin(H)**2))
    cost = simpson(np.exp(y)*excess,x=y)/(8*np.pi)
    rows = []
    assert np.linalg.matrix_rank(S)==6
    for r in (.2,.4,.8,1.6):
        F,_,H = sol.sol(np.log(r))[:3]
        f = np.r_[F,H*signs[1:]]
        single = np.r_[F+3*H,np.zeros(9)]
        np.testing.assert_allclose(S@f,S@single,atol=1.e-13)
        for t in (0.,.025):
            a,b = [state(x,.5,t) for x in (f,single)]
            gap = np.linalg.norm(a[-1]-b[-1])
            assert gap<1e-12
            rpm,freq,lines = spectrum(a)
            residual,n = harmonic(freq,lines.mean(0))
            extra = np.linalg.norm(blocks(f,.5,0,False)[0]-blocks(single,.5,0,False)[0])
            rows.append([r,t,gap,extra,cost,rpm[0],n,residual])
    save(out,'alias','radius hop generator_distance factor_state_distance mass_excess primary lines residual',rows)


def flow():
    _,sets = next(profiles())
    f,g = [angles[radii==.4][0] for angles,N in sets]
    rows = []
    summary = []
    period = 2*np.pi/np.log(3)
    for model,t in [('sites',0.),('sites',.025),('sites',.06),('factors',0.)]:
        site = model=='sites'
        def encode(x):
            return blocks(S@x if site else x,.5,t,site)[0]
        source,target = encode(f),encode(g)
        for kind,ref in [('isolated',source),('combined',target)]:
            p,V = np.linalg.eigh(ref)
            k = -np.log(p)
            base = V.conj().T@source@V
            norm = np.linalg.norm(source-target)
            steps = []
            for j in range(161):
                time = period*j/80
                phase = np.exp(-1j*k*time)
                rho = V@(phase[:,None]*base*phase.conj())@V.conj().T
                dist = np.linalg.norm(rho-target)/norm
                moved = np.linalg.norm(rho-source)/norm
                assert abs(dist-1)<1e-11
                if kind=='isolated':
                    assert moved<1e-11
                # Secondary X2 vector component normalised by target value.
                signal = None
                if not site:
                    signal = (np.trace(rho[4:8,4:8]@gamma[1])/
                              np.trace(target[4:8,4:8]@gamma[1])).real
                    exact = 0 if kind=='isolated' else np.cos(g[1])*(1-np.cos(time*np.log(3)))
                    assert abs(signal-exact)<1e-10
                rows.append([model,t,kind,time,dist,moved,signal])
                steps.append(moved)
            summary.append([model,t,kind,norm,max(steps),steps[80],steps[-1]])
    save(out,'flow','model hop reference modular_time distance_to_target departure X2_ratio',rows)
    save(out,'return','model hop reference initial_norm max_departure one_period two_periods',summary)


def hidden():
    # Keep every local Clifford-vector expectation fixed, vary a bivector.
    C = 1j*gamma[2]@gamma[3]
    q,angle = .5,.8
    u = np.array([np.cos(angle),np.sin(angle),0.,0.])
    X = np.einsum('a,aij->ij',u,gamma)
    B = -np.sin(angle)*gamma[0]+np.cos(angle)*gamma[1]
    rows = []
    for h in (0.,.1,.25,.4):
        rho = (np.eye(4)+q*X+h*C)/4
        np.testing.assert_allclose(np.trace(gamma@rho,axis1=1,axis2=2),q*u,atol=1e-14)
        p,V = np.linalg.eigh(rho)
        assert p.min()>0
        gap = np.log(p[:,None]/p[None,:])
        weight = (p[:,None]+p[None,:])*abs(V.conj().T@B@V)**2/2
        values = 2*np.arctanh(q/(1+h*np.array([1.,-1.])))
        rms = np.sqrt(np.sum(weight*gap**2))
        np.testing.assert_allclose(rms**2,values**2@((1+h*np.array([1.,-1.]))/2))
        rows.append([h,p.min(),*values,rms])
    save(out,'hidden','bivector minimum_probability gap_plus gap_minus rms',rows)


def compare():
    from matplotlib import pyplot as plt
    old = np.genfromtxt(prior/'cores.csv',names=True,delimiter=',')
    clocks = np.genfromtxt(out/'clocks.csv',names=True,delimiter=',')
    rows = []
    for c in clocks:
        row = old[(old['gravity']==c['gravity'])&(old['outer']==80)][0]
        ratio = row['mass']/row['bare_mass']
        rows.append([c['gravity'],c['q'],c['hop'],ratio,c['average_ratio'],
                     c['redshift_ratio'],c['average_ratio']-ratio])
    save(out,'comparison','gravity q hop mass_ratio modular_ratio weighted_ratio error',rows)
    fig,ax = plt.subplots(1,2,figsize=(10,4.2))
    sel = np.array([rows[i] for i in [1,6,8]])
    for idx,label,color in [(3,'Mass','#9e471a'),(4,'Modular RMS','#006966'),(5,'Lapse-weighted RMS','#5848a6')]:
        ax[0].plot(sel[:,0],sel[:,idx],'o-',label=label,color=color)
    ax[0].set(xticks=sel[:,0],xlabel='Gravity parameter',ylabel='Combined / isolated')
    ax[0].set_title('Does the clock follow mass?',loc='left',weight='bold')
    table = np.genfromtxt(out/'flow.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    f = table[(table['model']=='factors')&(table['reference']=='combined')]
    time = f['modular_time']*np.log(3)/(2*np.pi)
    ax[1].plot(time,f['X2_ratio'],color='#006966',label='Secondary signal / target')
    ax[1].plot(time,f['distance_to_target'],'--',color='#9e471a',label='Normalised state distance')
    ax[1].set(xlabel='Modular periods',ylabel='Relative magnitude',ylim=(-.1,2.7))
    ax[1].set_title('A signal without relaxation',loc='left',weight='bold')
    for a in ax:
        a.spines[['top','right']].set_visible(False)
        a.grid(axis='y',color='#e4e6eb')
        a.legend(frameon=False,fontsize=9)
    fig.tight_layout(pad=1.5)
    fig.savefig(out/'modular.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    clocks()
    alias_control()
    flow()
    hidden()
    compare()
