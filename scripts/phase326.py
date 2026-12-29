"""Lattice response controls. No bare Maxwell or winding-current term."""
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.linalg import eigvalsh
from scipy.special import expit
from phase161 import save
from phase307 import gamma, X,Y,Z
from phase235_core import L
from phase318 import metric

out = Path(__file__).resolve().parents[1]/'data'/'phase326'
pi = np.pi
G = np.array([np.kron(np.eye(2),g) for g in gamma])
T = np.array([np.kron(s,np.linalg.multi_dot(list(gamma))) for s in (X,Y,Z)])
eye = np.eye(8)


def lattice(n,R,b=1.,v=1.,w=1.,mirror=1,hand=1,shift=0.,warp=None,phase=None,width=1.,plane=False):
    xyz = np.indices((n,)*3).reshape(3,-1).T-(n-1)/2
    r = np.linalg.norm(xyz,axis=1)
    F = pi*np.clip((1-r/R)/width,0,1) if R else np.zeros_like(r)
    u = np.column_stack([np.cos(F),xyz*(np.sin(F)/np.maximum(r,1e-14))[:,None]])
    u[:,1] *= mirror
    if plane:
        u[:,1] = np.sin(F)
        u[:,2:] = 0
    H = -sum(sp.kron(sp.diags(b*u[:,i]),G[i],format='csr') for i in range(4))
    H -= sp.kron(sp.eye(n**3),(3*w+shift)*G[0],format='csr')
    idx = np.arange(n**3)
    for i in range(3):
        other = np.roll(idx.reshape((n,)*3),-1,axis=i).ravel()
        link = np.ones(n**3) if phase is None else np.exp(1j*phase[i])
        D = sp.csr_matrix((link,(idx,other)),shape=(n**3,n**3))
        J = sp.kron(D,(w*G[0]-1j*v*T[i]*(hand if i==0 else 1))/2,format='csr')
        H = H+J+J.getH()
    if warp is not None:
        _,N,wrot = metric(r,warp)
        S = sp.diags(np.repeat(np.sqrt(N),8))
        H = S@H@S
        # Optional orbital shift control, tapered to zero at the periodic seam.
        if warp:
            for i,axis,sign in [(0,1,-1),(1,0,1)]:
                other = np.roll(idx.reshape((n,)*3),-1,axis=i).ravel()
                D = sp.csr_matrix((np.ones(n**3),(idx,other)),shape=(n**3,n**3))
                P = (D-D.T)/(2j)
                W = sp.diags(sign*xyz[:,axis]*wrot*np.clip(n/2-r,0,1))
                H = H+sp.kron((W@P+P@W)/2,eye,format='csr')
    return H.tocsr()


def spectrum(*args,**kw):
    return eigvalsh(lattice(*args,**kw).toarray(order='F'),overwrite_a=True,check_finite=False)


def count(e):
    return int(np.sum(e<0)-len(e)//2)

def textures():
    rows = []
    values = {}
    cases = [('vacuum',{}),('linear',{'width':1.}),('wide',{}),
             ('mirror',{'mirror':-1}),('hand',{'hand':-1}),('warped',{'warp':0.}),
             ('slower',{'v':.5}),('regulator',{'w':.6}),('contrast',{'b':1.5}),
             ('relative',{'shift':2.}),('small',{}),('naive',{'w':0.})]
    for n in (5,6,7):
        for name,options in cases:
            if n==7 and name not in ('linear','wide'): continue
            if name=='naive' and n%2: continue
            R = {'vacuum':0,'small':1.5}.get(name,n/2)
            e = spectrum(n,R,**{'width':.55,**options})
            assert min(abs(e))>1.e-7
            # The constant vacuum has a symmetric spectrum even with positive lapse.
            thermal = expit(-e).sum()-len(e)/2
            values[n,name] = count(e)
            rows.append([n,name,R,options.get('width',.55),count(e),min(abs(e)),thermal])
            print(rows[-1],flush=True)
        save(out,'textures','side case radius width filled_charge min_abs_energy modular_charge',rows)
        if n<7:
            assert values[n,'vacuum']==0 and values[n,'relative']==0
            assert values[n,'wide']==values[n,'warped']==-values[n,'mirror']==-values[n,'hand']
    return values


def gauge():
    n = 4
    rng = np.random.default_rng(326)
    chi = rng.normal(size=(n,n,n))
    link = rng.normal(size=(3,n**3))
    grad = np.array([(chi-np.roll(chi,-1,axis=i)).ravel() for i in range(3)])
    phase = sp.diags(np.repeat(np.exp(1j*chi.ravel()),8))
    def error(R):
        a = lattice(n,R,phase=link+grad)-phase@lattice(n,R,phase=link)@phase.getH()
        return np.max(abs(a.data))
    assert max(error(0),error(2))<1e-12
    # A finite contractible disturbance: rotate in one target plane everywhere.
    # A global conjugation by a missing Clifford matrix anticommutes with H.
    assert count(spectrum(n,2,plane=True))==0
    out.mkdir(exist_ok=True,parents=True)

def response(n,k,b=1.,v=1.,w=1.,shift=0.,offset=.5):
    # Momentum along z. Link current along x is dH/dx.
    t = 2*pi*(np.arange(n)+offset)/n
    x,y,z = np.ix_(t,t,t)
    sx,sy = v*np.sin(x),v*np.sin(y)
    m = b+shift+w*(3-np.cos(x)-np.cos(y))
    ax,am = v*np.cos(x),w*np.sin(x)
    a2 = ax*ax+am*am
    def band(z):
        d = m-w*np.cos(z)
        sz = v*np.sin(z)
        E = np.sqrt(sx*sx+sy*sy+sz*sz+d*d)
        return d,sz,E,(sx*ax+d*am)/E
    d,s,E,j = band(z)
    D,S,F,J = band(z+k)
    dot = (sx*sx+sy*sy+s*S+d*D)/(E*F)
    contact = -4*np.mean((-sx*sx+d*w*np.cos(x))/E)
    para = 4*np.mean(((1+dot)*a2-2*j*J)/(E+F))
    zero = 4*np.mean((a2-j*j)/E)
    q2 = 4*np.sin(k/2)**2
    density = 4*np.mean((1-dot)/(E+F))
    optical = np.mean((a2-j*j)/E**3)
    compress = 8*np.mean(expit(-E)*expit(E))
    return np.array([density/q2,(zero-para)/q2,optical,contact-zero,compress,contact-para,density])


def finite():
    n = 4
    k = 2*pi/n
    wave = np.cos(k*np.indices((n,)*3)[2]).ravel()
    link = np.array([wave,wave*0,wave*0])
    def energy(x,y):
        H = lattice(n,0,phase=x*link)+sp.diags(np.repeat(y*wave,8))
        e = eigvalsh(H.toarray(),check_finite=False)
        return e[e<0].sum()
    ref = energy(0,0)
    rows = []
    mag,den = response(n,k,offset=0)[-2:]
    for h in (.01,.003):
        a = (energy(h,0)+energy(-h,0)-2*ref)/h**2/(wave@wave)
        b = -(energy(0,h)+energy(0,-h)-2*ref)/h**2/(wave@wave)
        rows.append([h,a,mag,b,den])
    save(out,'finite','step link_fd link_exact scalar_fd scalar_exact',rows)
    np.testing.assert_allclose([a,b],[mag,den],rtol=1.e-4,atol=2.e-8)


def bulk(values):
    rows,ratios = [],[]
    cases = [('wide',{}),('slower',{'v':.5}),('regulator',{'w':.6}),
             ('contrast',{'b':1.5}),('naive',{'w':0.})]
    branches = np.rint(np.linalg.eigvalsh(L)).astype(int)
    for l in np.unique(branches[1:]):
        cases.append(('mode'+str(l),{'shift':l/2}))
    result = {}
    for name,args in cases:
        for n in (32,48):
            samples = []
            for k in (.2,.1,.05):
                r = response(n,k,**args)
                rows.append([name,n,k,*r])
                samples.append(r)
            ext = (4*samples[-1]-samples[-2])/3
            if n==48:
                np.testing.assert_allclose(ext[:3],previous[:3],rtol=1.e-4,atol=1.e-8)
                np.testing.assert_allclose(ext[0],ext[2],rtol=2e-5)
                assert abs(ext[3])<1.e-8
            previous = ext
        result[name] = ext
    save(out,'bulk','case side k electric magnetic optical uniform_residual compressibility raw_transverse density',rows)
    def ratio(name,g,r,unit=1):
        ZE,ZB = r[:2]*unit**2
        g *= unit
        ratios.append([name,g,ZE,ZB,g*g/(4*pi*ZE),np.sqrt(ZB/ZE) if ZB>0 else None])
    for name,_ in cases[:5]:
        ratio(name,values[6,name],result[name])
    ratio('linear',values[6,'linear'],result['wide'])
    ratio('rescaled',values[6,'wide'],result['wide'],3)
    ratio('independent',12*values[6,'wide'],12*result['wide'])
    locked = sum(result['mode'+str(l)] if l else result['wide'] for l in branches)
    ratio('locked',values[6,'wide'],locked)
    save(out,'ratios','case g ZE ZB coulomb_ratio inferred_speed',ratios)


def flow():
    rows = []
    for width in np.linspace(.55,1,16):
        e = spectrum(5,2.5,width=width)
        i = len(e)//2
        rows.append([width,*e[i-1:i+2],count(e),expit(-e).sum()-i])
    assert rows[0][2]<0<rows[-1][2]
    save(out,'flow','width below crossing above filled modular',rows)
    clocks = []
    for j in (None,0.,.25,-.25):
        a = spectrum(5,0,warp=j)
        b = spectrum(5,2.5,warp=j,width=.55)
        clocks.append([str(j),count(a),count(b)-count(a),min(abs(b)),sum(expit(-b)-expit(-a))])
    save(out,'clocks','spin vacuum filled gap modular',clocks)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    f = np.genfromtxt(out/'flow.csv',delimiter=',',names=True)
    r = np.genfromtxt(out/'ratios.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    fig,(ax,bx) = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    ax.axhline(0,color='#434951',lw=1)
    ax.plot(f['width'],f['crossing'],'o-',color='#1c5983',ms=4)
    ax.axvspan(.58,.61,color='#eea545',alpha=.3)
    ax.set(title='One level crosses zero on the 5³ grid',xlabel='Transition width / texture radius',
           ylabel='Energy relative to chemical potential')
    ax.text(.625,-.036,'No extra occupied level',color='#1c5983')
    names = ['wide','regulator','slower','contrast','locked']
    labels = ['Baseline','Wilson weight 0.6','Hopping 0.5','Contrast b = 1.5','12 locked modes']
    vals = [r[r['case']==name]['coulomb_ratio'][0] for name in names]
    bars = bx.barh(labels,vals,color=['#1c5983']+['#00786e']*4)
    bx.bar_label(bars,fmt='%.2f',padding=3)
    bx.invert_yaxis()
    bx.set(title='Same induced unit, different response',xlabel='Conditional Coulomb coefficient',xlim=(0,19))
    for a in (ax,bx):
        a.spines[['top','right']].set_visible(False)
    fig.savefig(out/'response.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    gauge()
    finite()
    flow()
    bulk(textures())
    plot()
