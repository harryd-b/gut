"""Follow-up to Phase 188. Classical electrostatic RMS floor and plots."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from phase188 import base, alpha, hc, me, rp_H, dr_H, profile


def run(out):
    def read(name):
        return np.atleast_1d(np.genfromtxt(out/(name+'.csv'),names=True,delimiter=','))
    model = read('profile_checks')[-1]['rms_fm']
    atom = read('hydrogen')[0]
    c = atom['MHz_per_fm2']
    # Unit ball. Add field energy outside explicitly.
    energy = .5*(quad(lambda x:x**4,0,1)[0]+1)
    rms = np.sqrt(quad(lambda x:3*x**4,0,1)[0])
    assert abs(rms*energy-(3/5)**1.5) < 1e-12
    floor = energy*rms*alpha*hc/me
    upper = rp_H+2*dr_H
    assert floor > upper and model > 2*floor
    rows = [[name,r,c*r*r,energy*rms*alpha*hc/r] for name,r in
            [('H_central_all_budget',rp_H),('H_plus_2_errors_all_budget',upper),
             ('all_mass_electric',floor),('half_mass_electric',2*floor),('winding',model)]]
    base.save(out,'bounds','case radius_fm contact_MHz minimum_electric_MeV',rows)
    curve = read('electric')
    i = np.flatnonzero(curve['F']<=0)[0]
    left,right = curve['q_MeV'][i-1:i+1]
    form = profile(1e-5,160,1e-9,40000)[0]
    zero = brentq(form,left,right)
    print(rows,'first sampled sign change root',zero)
    fig, (a,b) = plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
    navy,teal,orange = '#17364c','#087f79','#be5020'
    a.plot(curve['q_MeV'],curve['intensity'],color=navy,lw=2.4)
    for row in read('thresholds'):
        q,y = row['q_MeV'],1-row['loss']
        a.scatter(q,y,color=orange,zorder=3)
        a.annotate(f'{100*(1-y):.0f}% loss at {q:.1f}',(q,y),xytext=(8,-5),
                   textcoords='offset points',fontsize=9)
    a.set(xlim=(0,260),ylim=(0,1.08),xlabel='Momentum transfer (MeV/c)',
          ylabel='Intensity relative to point charge',title='Static electric scattering')
    vals = [c*rp_H**2,c*floor**2,c*(2*floor)**2,atom['direct_MHz']]
    bars = b.barh(range(4),vals,color=[teal,navy,navy,orange],height=.62)
    b.set(yticks=range(4),yticklabels=['Hydrogen size term','Energy floor','Virial floor','Charged winding'],
          xlim=(0,1.9),xlabel='Contribution to 2S minus 2P (MHz)',title='Conditional hydrogen test')
    b.invert_yaxis()
    b.bar_label(bars,fmt='%.3f',padding=4)
    for ax in (a,b):
        ax.spines[['right','top']].set_visible(False)
    fig.savefig(out/'electric.png',dpi=155)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
