"""Aggregate uncertainty screens and illustrate a marked quartic phase."""
import sys
import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def read(folder,kind):
    return np.concatenate([np.genfromtxt(p,names=True,dtype=None,encoding='utf8',delimiter=',')
                           for p in sorted(folder.glob('*_'+kind+'.csv'))])


def report(folder):
    a = read(folder,'local')
    b = read(folder,'global')
    assert len(a)==6336 and len(b)==2160 and b['matched'].all()
    print('max power gap, fourth gap, total error',abs(b['gap']).max(),
          abs(b['fourth_gap']).max(),max(abs(b[k]-1).max() for k in ('total_plus','total_minus')))
    with (folder/'summary.csv').open('w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow('class rule positive_s usable resolved matched_resolved max_drift noise001_under005 noise01_under005'.split())
        for label in ('harmonic','mixed'):
            for rule in ('B11','B12','Q'):
                t = a[(a['s']>0)&(a['rule']==rule)&((np.char.str_len(a['pair'])==2)==(label=='harmonic'))]
                u = t[t['usable']==1]
                m = u[(u['resolved']==1)&(u['local_match']==1)]
                if label=='mixed' and len(m):
                    assert max(m['site'])<2 and max(abs(m['phase_gap']-np.pi))<1e-8
                writer.writerow([label,rule,len(t),len(u),sum(u['resolved']),len(m),
                                 np.nanmax(u['drift']),sum(u['noise001']<.05),sum(u['noise01']<.05)])
    r = np.genfromtxt(folder/'B-20_local.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
    v = r[(r['pair']=='h1')&(r['rule']=='Q')&(r['site']==2)&(r['usable']==1)]
    x = v['s']
    z = v['re_plus']+1j*v['im_plus']
    fig,ax = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    ax[0].semilogy(x,abs(z),'o-',color='#126955')
    ax[0].set_title('Quartic product magnitude')
    ax[0].set_ylabel('Unit-RMS input · log scale')
    ax[1].plot(x,abs(np.angle(z*z[0].conj())),'o-',label='Mesh estimate',color='#135e89')
    ax[1].plot(x,v['noise01'],'s--',color='#ab5015',label='1% perturbation effect')
    ax[1].legend(frameon=False)
    ax[1].set_title('Phase drift and noise sensitivity')
    ax[1].set_ylabel('Absolute angle (radians)')
    for p in ax:
        p.set_xticks(x)
        p.set_xlabel('Geodesic distance')
        p.grid(axis='y',alpha=.25)
    fig.suptitle('B−20   /   First harmonic form at marked site 2')
    fig.savefig(folder/'phase.png',dpi=150)
    plt.close(fig)


if __name__ == '__main__':
    report(Path(sys.argv[1]))
