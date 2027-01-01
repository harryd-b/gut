"""Real-axis delay and peak decay against outgoing root prediction."""
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import find_peaks

out = Path(sys.argv[1])
def load(name):
    return np.loadtxt(out/(name+'.csv'), delimiter=',', skiprows=1)

omega, gamma = load('roots')[0, 4:6]
data = load('scan_400')
k, delay = data[(data[:, 0] == 24)][:, [1, 3]].T
pulses = load('pulses')
fits = load('prediction')
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.3))
fig.subplots_adjust(left=.08, right=.98, top=.82, bottom=.21, wspace=.24)
ink, blue, red = '#192e43', '#006d77', '#ae4729'
for ax in (a, b):
    ax.spines[['right', 'top']].set_visible(False)
    ax.grid(axis='y', alpha=.22)
    ax.tick_params(colors=ink)
a.plot(k, delay, color=blue, lw=2.4)
a.axhline(0, lw=.8, color=ink)
a.axvline(omega, color=red, ls='--', lw=1.2)
a.text(1.67, 1.53, 'Peak at 1.40', color=ink)
a.set(xlim=(0, 8), xlabel='Angular frequency', ylabel='Delay relative to free propagation')
a.set_title('A single broad delay peak', loc='left', weight='bold', color=ink)
for width, color, mark in [(.8, blue, 'o'), (1.2, red, 's')]:
    t, signal = pulses[(pulses[:, 0] == .0025) & (pulses[:, 2] == width) &
                       (pulses[:, 3] == 0), 4:6].T
    coef = fits[(fits[:, 0] == .0025) & (fits[:, 1] == width)][0, 4:6]
    time = np.linspace(3, 18, 1000)
    amp = np.linalg.norm(coef)*omega/np.hypot(omega, gamma)
    b.semilogy(time, amp*np.exp(-gamma*time), color=color, lw=1.6)
    idx = find_peaks(abs(signal))[0]
    idx = idx[(t[idx] >= 3) & (t[idx] <= 18)]
    b.scatter(t[idx], abs(signal[idx]), color=color, marker=mark, s=34,
              label=f'Pulse width {width:g}')
b.set_title('Both pulses fade at the same rate', loc='left', weight='bold', color=ink)
b.set(xlim=(3, 18.5), xlabel='Time', ylabel='Absolute peak amplitude')
b.legend(frameon=False)
fig.text(.08, .045, 'Model units. Dashed line marks the outgoing frequency. Solid lines at right predict the pulse extrema from the outgoing root.', color=ink, fontsize=9)
fig.savefig(out/'resonance.png', dpi=150)
