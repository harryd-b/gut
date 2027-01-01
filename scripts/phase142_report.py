"""Aggregate gates separately, preserving failed coarse runs."""
from pathlib import Path
import csv
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from phase126_shapes import shapes

folder = Path(sys.argv[1])


def read(name,kind):
    return np.genfromtxt(folder/(name+'_'+kind+'.csv'),delimiter=',',names=True,
                         encoding='utf8',dtype=None)


def correlation(a,level,n):
    t = a[(a['space']==level)&(a['angles']==n)&(a['depth']==7)]
    assert len(t)==17
    return np.array([t[k] for k in ('c1','c2','c3')])


def summary():
    for name,_ in shapes():
        raw = read(name,'direction')
        prev = np.inf
        for depth in (5,6):
            a = raw[(raw['depth']==depth)&(raw['angles']==1024)]
            peak = max(a[k].max() for k in ('err1','err2','err3','err4'))
            assert len(a)==17 and peak<prev and peak<.02 and max(a['change'])<.005
            prev = peak
        row = [name,peak,max(a['change']),max(a['gram_error']),max(a['seam'])]
        if name in ('O','A+20','B-20'):
            t = read(name,'control')
            u = read(name,'spatial')
            original = abs(correlation(t,3,2048)-correlation(t,2,2048)).max()
            refined = abs(correlation(u,4,256)-correlation(u,3,256)).max()
            fine = u[(u['space']==4)&(u['angles']==256)]
            ang = max(fine['change'])
            error = max(fine['error'])
            angular_check = abs(correlation(t,3,2048)-correlation(u,3,256)).max()
            p = read(name,'periods')
            p = p[(p['count']==2048)&(p['depth']==7)]
            assert len(p)==11
            row += [original,refined,ang,error,angular_check,max(p['errH']),max(p['errDF'])]
            b = read(name,'bands')
            for level in (2,3,4):
                t = b[b['space']==level]
                assert len(t)==4*257
                row.append(max((abs(t[key]-t['target']).reshape(4,-1).sum(1)
                                +t['tail'][::257]).max() for key in ('h1','h2','h3','h4')))
            assert max(ang,refined,angular_check)<.005 and max(error,*row[10:12])<.02
        yield row+['']*(15-len(row))


def figure():
    x = np.linspace(0,4,401)
    F = lambda t: 1/np.cosh(t/2)**2
    V = lambda t: 8*np.log(np.cosh(t/2))
    for s in np.arange(17)/4:
        assert abs(quad(lambda t:2*(s-t)*F(t),0,s)[0]-V(s))<1e-10
    fig,ax = plt.subplots(1,2,figsize=(10,4),layout='constrained')
    ax[0].plot(x,F(x),label='First-band amplitude',color='#135e89')
    ax[0].plot(x,F(x)**2,label='First-band power fraction',color='#a54d1b')
    t = read('B-20','direction')
    t = t[(t['depth']==6)&(t['angles']==1024)]
    ax[0].scatter(t['s'],t['response'],s=20,facecolors='none',edgecolors='#111111',
                  label='B−20 sampled amplitude',zorder=3)
    ax[0].legend(frameon=False,fontsize=9)
    ax[0].set_title('Signal in the first angular band')
    ax[1].plot(x,V(x),lw=2,color='#126955')
    ax[1].set_title('Path integral variance / initial mean square')
    ax[1].text(.05,.87,'Analytic prediction',transform=ax[1].transAxes,color='#126955')
    for a in ax:
        a.set(xlabel='Geodesic distance',xlim=(0,4),ylim=(0,None))
        a.grid(axis='y',alpha=.2)
    fig.savefig(folder/'response.png',dpi=150)
    plt.close(fig)


with (folder/'summary.csv').open('w',newline='') as out:
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow('shape peak change gram_error seam original_space refined_space angle control cross_angle period_h period_df L1_128 L1_512 L1_2048'.split())
    writer.writerows(summary())
figure()
