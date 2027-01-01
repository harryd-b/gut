"""Compare carrier guidance, actual motion and single-beam scattering."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase192 import levels, ratios, omega, START, STOP, save

k = np.sqrt(omega**2-1)
grid = np.linspace(-1,1,21)


def run(out):
    def read(name):
        return pd.read_csv(out/(name+'.csv'))
    trace,incident,runs = map(read,('trace','incident','runs'))
    traj = dict(tuple(trace.groupby('name')))
    fields = dict(tuple(incident.groupby('name')))
    t = traj['free'].t.to_numpy()
    gate = (t>=START-1e-8)&(t<=STOP+1e-8)
    u = t[gate]

    def position(name,marker='position'):
        x = traj[name][marker].to_numpy()
        return np.convolve(x,np.ones(33)/33,mode='same')[gate]

    def final(name):
        return traj[name].position.iloc[-1]

    def slope(a):
        return np.polyfit(u,a,1)[0]

    def beams(name):
        tab = fields[name]
        assert np.allclose(tab.t,u)
        return tuple(tab[[f'{c}{i}' for i in range(21)]].to_numpy() for c in ('I','J'))

    def rel(a,b):
        return np.linalg.norm(a-b)/np.linalg.norm(b)

    def sample(field,x):
        assert np.max(abs(x))<1
        return np.array([np.interp(z,grid,row) for z,row in zip(x,field)])

    def metrics(name):
        return np.array([slope(position(name)),final(name)])

    rows,controls,mesh,scaling = [],[],[],[]
    for ratio in ratios:
        for A in levels:
            stem = f'{A}_{ratio}'
            I,J = beams(f'incident_{stem}_1')
            Im,Jm = beams(f'incident_{stem}_-1')
            ideal = A**2*(1+ratio**2+2*ratio*np.cos(2*k*grid))
            change = rel(Im,I)
            mirror = rel(Im[:,::-1],I)
            symmetry = max(abs(position(f'core_{stem}_1')+position(f'core_{stem}_-1')))
            assert mirror<1e-8 and symmetry<1e-8
            controls.append([ratio,A,change,rel(I,np.broadcast_to(ideal,I.shape)),
                             rel(I,np.broadcast_to(I.mean(0),I.shape)),mirror,
                             J.min(),Jm.max(),symmetry,int(change<.05 and J.min()>0 and Jm.max()<0)])
            for d,light,current in [(1,I,J),(-1,Im,Jm)]:
                name = f'core_{stem}_{d}'
                x = position(name)
                v = slope(x)
                speed = sample(current,x)/(omega*sample(light,x))
                ideal_v = d*k*(1-ratio**2)/(omega*(1+ratio**2+2*ratio*np.cos(2*k*x)))
                prediction = final(f'single_{A}_{d}')+final(f'single_{A*ratio}_{-d}')-final('free')
                delta = final(name)
                rows.append([ratio,A,d,speed.mean(),ideal_v.mean(),v,
                             slope(position(name,'centroid')),delta,prediction,
                             abs(delta-prediction)/abs(delta),int(abs(v/speed.mean()-1)<.2)])
        for marker in ('speed','shift'):
            idx = int(marker=='shift')
            a = np.array([abs(metrics(f'core_{A}_{ratio}_1')[idx]) for A in levels])
            scaling.append([ratio,marker,*a,np.log2(a[0]/a[-1])/2])
    ref = abs(metrics('core_0.08_0.5_1'))
    for A in levels:
        coarse,fine = metrics(f'core_{A}_0.5_1'),metrics(f'fine_{A}')
        mesh.append([A,*coarse,*fine,*(abs(coarse-fine)/ref)])
        assert np.max(abs(coarse-fine)/ref)<.1
        assert np.max(abs(metrics(f'balanced_{A}')))<1e-8
    save(out,'comparison','ratio A direction measured_guide ideal_guide core_speed centroid_speed final single_sum residual_fraction guide_agrees',rows)
    save(out,'controls','ratio A intensity_change ideal_error time_variation mirror_error min_current max_reverse_current path_symmetry passed',controls)
    save(out,'mesh','A speed shift fine_speed fine_shift speed_diff_relative shift_diff_relative',mesh)
    save(out,'scaling','ratio observable full half quarter exponent',scaling)
    assert runs.drift.max()<1e-4
    fig,(ax,bx,cx) = plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
    navy,orange,teal = '#17364c','#bb4c19','#06786e'
    for d,c,label in [(1,orange,'Rightward current'),(-1,navy,'Leftward current')]:
        I,_ = beams(f'incident_0.08_0.5_{d}')
        ax.plot(grid,I.mean(0),color=c,ls='-' if d==1 else '--',lw=2,label=label)
        bx.plot(u,position(f'core_0.08_0.5_{d}'),color=c,lw=2,label=label)
    ax.set(title='Same incident pattern',xlabel='Position',ylabel='Mean carrier intensity')
    bx.set(title='Core moves against the current',xlabel='Time',ylabel='Cycle-averaged position')
    ax.legend(frameon=False,fontsize=8,loc='lower center')
    bx.axhline(0,color='grey',lw=.6)
    for ratio,c in zip(ratios,(teal,navy)):
        a = np.array([r for r in rows if r[0]==ratio and r[2]==1])
        cx.plot(a[:,1]**2,-a[:,8],color=c,label=f'Beam ratio {ratio}')
        cx.scatter(a[:,1]**2,-a[:,7],color=c,facecolors='none',s=75)
    cx.set(title='Single-beam sum and data',xlabel='Strong amplitude squared',
           ylabel='Final leftward displacement')
    cx.legend(frameon=False,fontsize=8)
    for axis in (ax,bx,cx):
        axis.spines[['top','right']].set_visible(False)
        axis.grid(axis='y',alpha=.15)
    fig.savefig(out/'reversal.png',dpi=155)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
