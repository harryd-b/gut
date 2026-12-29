"""One graph-valued winding, common and relative vector response."""
from pathlib import Path
from itertools import product, combinations
import numpy as np
from scipy.integrate import simpson
from phase161 import save
from phase235_core import A,L
from phase282gravity import solve,step,record
from phase284stability import hessian
from phase294rotation import solve as rotate

out = Path(__file__).resolve().parents[1]/'data'/'phase329'
out.mkdir(exist_ok=True,parents=True)
pi = np.pi


def graph():
    signs = np.array(list(product((1,-1),repeat=11)))
    signs = np.column_stack([np.ones(len(signs),int),signs])
    rows = []
    modes = []
    for lam in (0,4,6,8):
        mask = np.all(signs@L==lam*signs,axis=1)
        P = np.eye(12,dtype=int)
        for other in (0,4,6,8):
            if other!=lam:
                P = P@(L-other*np.eye(12,dtype=int))
        triples = [t for t in combinations(range(12),3) if not P[list(t)].sum(axis=0).any()]
        assert bool(triples)==(lam in (4,6))
        for sig in signs[mask]:
            modes.append(sig)
            edges = int((sig@L@sig)//4)
            B = A*sig[:,None]*sig[None,:]
            H = np.diag(B.sum(axis=1))-B
            np.testing.assert_array_equal(H,L*sig[:,None]*sig[None,:]-lam*np.eye(12))
            ev = np.linalg.eigvalsh(H)
            rows.append([''.join('+' if x>0 else '-' for x in sig),lam,
                         edges,sig.sum(),sig.mean(),int(np.sum(ev< -1.e-9)),ev[0]])
    assert len(modes)==11
    save(out,'signs','pattern eigenvalue disagreements sum_degree flux negative_per_axis lowest',rows)
    rows = []
    # Simultaneously diagonal frame ansatz, fixing the three signs at site zero.
    for i,j,k in product(range(11),repeat=3):
        det = modes[i]*modes[j]*modes[k]
        eig = [int(m@L@m//12) for m in (modes[i],modes[j],modes[k])]
        rows.append([i,j,k,int(len(set(eig))==1),det.sum(),det.mean()])
    save(out,'frames','x y z single_eigenvalue sum_degree flux',rows)


def cores():
    rows = []
    for lo,hi,n,tol in [(1e-4,40,1000,2e-7),(5e-5,80,2400,2e-8)]:
        for s,m2 in [(1.,0.),(0.,0.),(0.,.25),(0.,1.)]:
            sol = solve(s,lo,hi,tol)
            for k in (.05,.10):
                sol = step(s,k,lo,hi,tol,sol,lock=m2)
                row = record(s,k,lo,hi,sol,lock=m2)
                assert abs(row['degree']-1)<1e-6
                def low(relative):
                    return hessian(None,hi,n,not relative,sol.sol,k,rate=0.,
                                   share=s,lock=m2,relative_bound=relative)
                rot = rotate(100*s,k,2*n,hi,profile=sol.sol)
                y = np.linspace(np.log(lo),np.log(hi),16001)
                F,u,V,h,C,a = sol.sol(y)
                weight = np.exp(3*y+a)/(8*pi)
                I2,I4 = [simpson(weight*np.sin(F)**p,x=y) for p in (2,4)]
                rows.append([hi,s,m2,k,row['massRatio'],row['half'],row['center'],
                             row['minN'],low(False),low(True),rot['inertia'],rot['central'],
                             rot['balance'],I2,I4,-m2*I2/3, row['integralError']])
                print(np.round(rows[-1][:11],7),flush=True)
    save(out,'cores','outer s m2 gravity mass radius clock minN radial relative_lower inertia drag balance I2 I4 opposite_turn mass_error',rows)
    a,b = np.split(np.array(rows),2)
    np.testing.assert_allclose(a[:,4:8],b[:,4:8],rtol=.0002)
    np.testing.assert_allclose(a[:,8:11],b[:,8:11],rtol=.03)

def diagnostics():
    from phase161 import qp
    f = np.genfromtxt(out/'frames.csv',names=True,delimiter=',')
    rows = []
    # Orthogonal forcing after removing the shared radial equation.
    # This profile is a test of the source mismatch, not a mixed solution.
    s = 1/9
    sol = step(s,.1,5e-5,80,2e-8,solve(s,5e-5,80,2e-8),lock=1.)
    r = np.geomspace(.001,30,2001)
    F,u,V,h,C,a = sol.sol(np.log(r))
    scale = np.max(abs(qp(F)*h)/r**2)
    for total in np.unique(f['sum_degree']):
        count = np.sum((f['single_eigenvalue']==1)&(f['sum_degree']==total))
        m = total/12
        miss = abs(m)*np.sqrt(1-m*m)
        rows.append([int(total),int(count),m,miss,miss*scale])
    save(out,'projection','sum_degree patterns flux rms_factor example_residual',rows)
    assert sum(x[1] for x in rows)==1001 and scale>0

    core = np.genfromtxt(out/'cores.csv',names=True,delimiter=',')
    fine = core[core['outer']==80]
    rows = []
    for k in (.05,.10):
        b = fine[fine['gravity']==k]
        for x in b[1:]:
            m2 = x['m2']
            axis = m2==0
            # 24 opposing edges. Rotate all negative sites around the third axis.
            z,w = np.polynomial.legendre.leggauss(12)
            def change(theta):
                dot = z*z+(1-z*z)*np.cos(theta)
                if axis:
                    return (1/8)*2*x['I4']*(w@(1-dot**2))/2
                return (m2/8)*2*x['I2']*(w@(2*dot-2))/2
            curvature = (8/3)*(1/8)*x['I4'] if axis else x['opposite_turn']
            measured = (change(.001)+change(-.001)-2*change(0.))/.001**2
            np.testing.assert_allclose(curvature,measured,rtol=1.e-6)
            rows.append([k,'axis' if axis else 'difference',m2,x['mass']/b[0]['mass'],
                         curvature,measured])
    save(out,'families','gravity locking m2 mass_ratio turn_curvature finite_difference',rows)
    assert np.min(fine['relative_lower'])>0 and np.min(fine['radial'])>0
    ref = np.genfromtxt(out.parent/'phase328/cores.csv',names=True,delimiter=',')
    neutral = ref[(ref['outer']==80)&(ref['s']==0)]
    np.testing.assert_allclose(fine['mass'][2:4],neutral['mass'],rtol=1.e-7)
    rows = []
    for g in (.5,1.,2.):
        # Exact dilation of the common Maxwell-only branch.
        for x in fine[:2]:
            rows.append([g,x['gravity'],g*g/(4*pi),g*x['mass'],g*x['radius'],x['clock']])
    save(out,'couplings','g gravity alpha mass radius clock',rows)


def plot():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    f = np.genfromtxt(out/'families.csv',names=True,delimiter=',',dtype=None,encoding='utf8')
    f = f[f['gravity']==.1]
    fig,(a,b) = plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    names = ['Axis','Weak difference','Full difference']
    colors = ['#00776b','#ba6228','#a03d32']
    for ax,key,title,scale in [(a,'mass_ratio','Neutral / charged mass',1),
                               (b,'turn_curvature','Energy curvature for a relative turn',1000)]:
        vals = scale*f[key]
        bars = ax.barh(names,vals,color=colors)
        ax.bar_label(bars,fmt='%.3f',padding=4)
        ax.set_title(title)
        ax.invert_yaxis()
        ax.spines[['top','right']].set_visible(False)
        ax.axvline(0,color='#27394b',lw=1)
    a.set_xlim(0,1.02)
    b.set_xlim(-1.12,.82)
    b.set_xlabel('Energy curvature × 1,000 (model units)')
    fig.suptitle('Balanced winding at gravity strength 0.10')
    fig.savefig(out/'families.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    graph()
    cores()
    diagnostics()
    plot()
