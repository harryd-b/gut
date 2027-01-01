"""Two distinct modular tests. Curves on the left, pole diagnostics on the right."""
from pathlib import Path
import sys
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(sys.argv[1])
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.5))
fig.subplots_adjust(left=.08, right=.975, top=.81, bottom=.23, wspace=.28)
ink, blue, rust = '#162e43', '#006e72', '#b64a26'
for ax in (a, b):
    ax.spines[['right','top']].set_visible(False)
    ax.tick_params(colors=ink)
    ax.grid(axis='y', alpha=.18)
with (out/'curves.csv').open() as stream:
    rows = list(csv.DictReader(stream))
for name, color, label in [('0.1', ink, 'z = 0.1'), ('development', rust, 'Original windows'),
                           ('0.99999999', blue, 'z = 0.99999999')]:
    t, y = np.array([(float(r['time']), float(r['return'])) for r in rows if r['shape']==name]).T
    a.plot(t, y, color=color, lw=2.4, label=label)
a.set(xlim=(0,2), ylim=(0,1.03), xlabel='Modular time', ylabel='Normalized gap correlation')
a.set_title('Window geometry slows the fade', loc='left', color=ink, weight='bold')
a.legend(frameon=False, loc='center right', fontsize=9)
control = np.loadtxt(out/'control.csv', delimiter=',', skiprows=1)
b.loglog(control[:, 0], control[:, 4], 'o-', color=blue, lw=2, ms=5)
bench = np.loadtxt(out.parent/'phase169/fine.csv', delimiter=',', skiprows=1)[-1, 6]
b.axhline(bench, color=rust, ls='--')
b.text(.003, bench*1.55, 'Phase 169 benchmark', color=rust, fontsize=9)
b.set(xlabel='Inserted coupling between pair and chain', ylabel='Cycles per amplitude e-fold', ylim=(.1,2e8))
b.set_title('A separate model can sustain ringing', loc='left', color=ink, weight='bold')
fig.text(.08, .04, 'Left and right use different systems. The window calculation does not supply the adjustable coupling on the right.', color=ink)
fig.savefig(out/'comparison.png', dpi=150)
