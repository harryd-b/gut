"""Plot the time ratio and a separate real-frequency check."""
import sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(sys.argv[1])
def load(name):
    return np.loadtxt(out/(name+'.csv'), delimiter=',', skiprows=1)

data = load('fine')
k = data[:, 0]
fig, (a,b) = plt.subplots(1, 2, figsize=(11, 4.4))
fig.subplots_adjust(left=.09, right=.975, top=.81, bottom=.23, wspace=.28)
ink, blue, rust = '#142f43', '#006e72', '#b64a26'
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(colors=ink)
    ax.grid(axis='y', alpha=.2)
a.semilogy(k, data[:, 8], 'o-', color=blue, lw=2, ms=4, label='Amplitude decay time')
a.semilogy(k, 1/data[:, 1], '--', color=rust, lw=2, label='Central clock alone')
a.set(xlim=(0,.412), xlabel='Gravitational coupling κ', ylabel='Factor relative to flat space')
a.set_title('Decay slows more than the clock', loc='left', color=ink, weight='bold')
a.legend(frameon=False, loc='upper left')
v = load('real')
v = v[v[:, 0] == .4]
x = np.linspace(-3, 3, 301)
b.plot(x, 1/(1+x*x), color=rust, lw=2, label='Pole prediction')
b.scatter(v[:, 1], v[:, 4], s=25, edgecolors=blue, facecolors='white', zorder=3, label='Real-frequency test')
b.set(xlabel='Offset from resonance in units of γ', ylabel='Normalized core response', ylim=(0,1.08))
b.set_title('Independent width check at κ = 0.40', loc='left', color=ink, weight='bold')
b.legend(frameon=False, loc='upper right', fontsize=8)
fig.text(.09,.04,'Each point on the left changes gravitational coupling. The model does not select a physical value of κ.', color=ink)
fig.savefig(out/'clock.png', dpi=150)
