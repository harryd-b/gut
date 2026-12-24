"""Compare a reduced detector and one actual two-window gap response."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from phase150_core import mehler, panels, pi

out = Path(sys.argv[1])
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
fig.subplots_adjust(left=.085, right=.98, bottom=.22, top=.78, wspace=.3)
navy, teal, red = '#172f48', '#00786f', '#b14027'
for ax in axes:
    ax.grid(axis='y', color='#dbe2e8')
    ax.spines[['right', 'top', 'left']].set_visible(False)
    ax.tick_params(colors=navy)
    ax.set_xlabel('Modular time', color=navy)
    ax.axhline(0, color=navy, linewidth=.6)
    ax.set_xlim(0, 5)
s = np.linspace(0, 5, 501)
a, b = axes
for c, color, label in [(.1, teal, 'Separable'), (.2, red, 'Entangled')]:
    d = np.hypot(.25, c)
    omega = np.log((.375+d)/(.375-d))
    a.plot(s, -2*c*np.sin(omega*s)/d, color=color, lw=2, label=f'{label}  c = {c:g}')
a.set_ylabel('Signed response per unit perturbation', color=navy)
a.set_title('Fixed detector in the two-bit model', loc='left', color=navy, weight='bold')
z = 1-(np.sinh(.1)/np.sinh(.35))**2
w, q = panels(128, 64, 4)
weights = q*np.tanh(pi*w)/w*(np.exp(-np.arccos(1-2*z)*w)/abs(mehler(z, w, 128)))**2
weights /= weights.sum()
k = 2*pi*w
omega = np.sqrt(weights@k**2)
b.plot(s, np.cos(omega*s), '--', color=red, lw=1.7, label='Single oscillator')
b.plot(s, np.cos(np.outer(s, k))@weights, color=teal, lw=2.4, label='Gap correlation')
b.axvline(2*pi/omega, color=navy, ls=':', lw=1)
b.set_title('Two-window model at the predicted return', loc='left', color=navy, weight='bold')
b.set_ylabel('Normalized correlation', color=navy)
for ax in axes:
    ax.legend(loc='lower left', bbox_to_anchor=(0, 1.11), ncol=2, fontsize=9, frameon=False)
fig.text(.085, .04, 'Time is defined separately in each model. The dotted line marks one period inferred from the initial curvature.', color=navy, fontsize=10)
fig.savefig(out/'comparison.png', dpi=150)
