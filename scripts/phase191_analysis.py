"""Evaluate motion and phase independently of the evolution loop."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase191 import W, START, STOP, save, fringe


def run(out):
    def read(name):
        return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8')
    data,runs,carrier = map(read,('trace','runs','carrier'))
    def get(name):
        return data[data['name']==name]
    t = get('free')['t']
    gate = (t>=START-1e-8)&(t<=STOP+1e-8)
    u = t[gate]
    def cycle(y):
        return np.convolve(y,np.ones(33)/33,mode='same')[gate]
    def rms(y):
        return np.sqrt(np.mean(y*y))
    def travel(y):
        return y[-1]-y[0]
    def pos(name):
        return cycle(get(name)['position'])
    def final(name):
        return get(name)['position'][-1]
    summary,patterns,phases = [],[],[]
    nodes = []
    for move in (0,1):
        a = get(f'pattern_{move}')[gate]
        ksum = sum(np.sqrt((1.8+s*.06*move)**2-1) for s in (1,-1))
        rel = np.unwrap(a['relative_phase'])
        rel += 2*np.pi*round((np.pi-rel[0])/(2*np.pi))
        x = (np.pi-rel)/ksum
        nodes.append(x)
        target = fringe(1.8,move)*(u-START)
        patterns.append([move,2*np.pi/ksum,travel(target),travel(x),
                         rms(x-target),max(abs(x-target)),max(abs(a['imbalance']))])
    assert runs['drift'].max()<1e-4 and max(abs(carrier['drift']))<1e-4
    for run in runs[runs['core']==1]:
        name = run['name']
        a = get(name)
        x = pos(name)
        err = abs(a['position'][-1]-a['centroid'][-1])
        assert err < .02, (name,err)
        separation = x-nodes[1]*run['move']
        summary.append([name,x[0],x[-1],travel(x),rms(separation) if name in
                        ('move_p','move_m','phase2') else np.nan,
                        np.mean(a['position'][gate][-33:]),final(name),err,
                        travel(cycle(a['centroid'])),a['local_energy'][-1]])
    for coarse,fine in [('move_p','fine_1'),('phase2','fine_0')]:
        assert abs(travel(pos(coarse))-travel(pos(fine)))<.03
    residuals = []
    for mean,name in [(1.74,'detune_m'),(1.8,'phase0'),(1.86,'detune_p')]:
        c = carrier[np.isclose(carrier['mean'],mean)]
        assert np.allclose(c['t'],u)
        inc = np.unwrap(c['angle'])
        ref = 3*np.unwrap(get('free')['angle'][gate])-inc
        diff = 3*np.unwrap(get(name)['angle'][gate])-inc
        def drift(y):
            return np.polyfit(u,y,1)[0]*(STOP-START)
        phases.append([mean,travel(inc)/(STOP-START),np.ptp(diff),drift(diff),
                       drift(ref),min(c['amplitude']),max(c['amplitude'])])
        residuals.append(diff-diff[0])
    sums = []
    for move,name in [(0,'phase2'),(1,'move_p')]:
        a,b = (final(f'single_{move}_{s}') for s in (1,-1))
        sums.append([move,a,b,a+b,final(name),final(name)-a-b])
    save(out,'transport','name start stop travel node_rms last_cycle final marker_gap centroid_travel final_local_energy',summary)
    save(out,'patterns','move spacing nominal measured rms_error max_error max_imbalance',patterns)
    save(out,'phase','mean measured excursion drift free_drift min_amp max_amp',phases)
    save(out,'superposition','moving right left sum observed residual',sums)
    fig,axes = plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
    navy,orange,teal = '#17364c','#b94d20','#097a72'
    ax,bx,cx = axes
    ax.plot(u,nodes[1],color=orange,label='Moving minimum')
    ax.plot(u,pos('move_p'),color=navy,label='Core')
    ax.set(title='Does the core follow?',ylabel='Position')
    for name,color,label in [('offset_p',orange,'Start at +0.6'),('phase2',navy,'Start at 0'),
                             ('offset_m',teal,'Start at −0.6')]:
        bx.plot(u,pos(name),color=color,label=label)
    bx.set(title='Does it return?',ylabel='Position',ylim=(-1.15,.85))
    for mean,diff,color in zip([1.74,1.8,1.86],residuals,[orange,navy,teal]):
        cx.plot(u,diff,color=color,label=f'{mean:.2f}')
    cx.set(title='Does its phase lock?',ylabel='Change in phase mismatch (rad)')
    for a in axes:
        a.spines[['right','top']].set_visible(False)
        a.set_xlabel('Time in model units')
        a.legend(frameon=False,fontsize=8,loc='upper left' if a==ax else 'lower left',
                 ncol=1 if a==ax else 3,handlelength=1.1,columnspacing=.8)
        a.grid(axis='y',alpha=.15)
    fig.savefig(out/'tracking.png',dpi=150)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
