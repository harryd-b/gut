"""Arrival intervals and illustration for Phase 185."""
import sys
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def summarize(out):
    pairs = pd.read_csv(out/'response.csv').query("mode=='fixed' and gap>0").copy()
    # If a crossing was observed, changing the scale multiplies its time.
    # Allow a full sample of uncertainty on both the target and observation.
    step = .00125
    pairs['lower'] = (pairs.b5-step-.05)/pairs.t5
    pairs['upper'] = (pairs.b5+.05)/(pairs.t5-step)
    keys = ['h','wall','free','radius','basis','k']
    limits = pairs.groupby(keys).agg(seen=('t5','count'), lower=('lower','max'), upper=('upper','min'))
    limits['incompatible'] = limits.lower > limits.upper
    limits.to_csv(out/'intervals.csv', float_format='%.10g', lineterminator='\n')
    print(limits.incompatible.sum(), len(limits), limits.seen.min())
    data = pd.read_csv(out/'curves.csv').query('free==0')
    fig, axes = plt.subplots(3, 1, figsize=(9, 7), sharex=True, constrained_layout=True)
    for j, ax in enumerate(axes, 1):
        a = data.query("j==@j and basis=='sine' and k==8")
        b = data.query("j==@j and basis=='cell' and k==32")
        ax.axvspan(0, .6*j-.4, color='#e5ebf0')
        ax.plot(a.t, a.physical, color='#142e42', lw=2, label='Physical wave')
        ax.plot(a.t, a.predicted, color='#bf4914', label='8 sine modes')
        ax.plot(b.t, b.predicted, color='#067d74', ls='--', label='32 cells')
        ax.set(xlim=(0, 2.7), ylabel='Response', title=f'Detector at r = {.4+.6*j:.1f}')
        ax.spines[['top','right']].set_visible(False)
    axes[0].legend(frameon=False, ncol=3, fontsize=9)
    axes[-1].set_xlabel('Time in model units   ·   Shading marks the interval before causal contact')
    fig.suptitle('Charged background   /   One impulse at r = 0.4', fontsize=15)
    fig.savefig(out/'arrival.png', dpi=160)
    plt.close(fig)


if __name__ == '__main__':
    summarize(Path(sys.argv[1]))
