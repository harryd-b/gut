"""Meridional view of the signed shell charge, with common colour scale."""
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import SymLogNorm
from phase167 import Space, background, np

space = Space(background(), 2, 2)
fig, axes = plt.subplots(1, 5, figsize=(13, 3.9))
fig.subplots_adjust(left=.04, right=.98, bottom=.31, top=.82, wspace=.12)
t = np.linspace(-1.65, 1.65, 501)
u, z = np.meshgrid(t, t)
r = np.hypot(u, z)
mu = z/np.maximum(r, 1.e-8)
from scipy.interpolate import RegularGridInterpolator
for ax, name, title in zip(axes, ('polar', 'four', 'fold', 'layer', 'sphere'),
                            ('Polar stretch', 'Fourth harmonic', 'Angular fold', 'Reversed layer', 'Common limit')):
    energy, _ = space.evaluate(space.start(name))
    interp = RegularGridInterpolator((space.x[:, 0].log().numpy(), np.cos(space.theta.numpy())),
                                      space.density.numpy(), bounds_error=False, fill_value=None)
    values = interp((np.log(np.maximum(r, .001)), mu))
    im = ax.imshow(values, origin='lower', extent=(-1.65, 1.65, -1.65, 1.65),
                   cmap='RdBu', norm=SymLogNorm(linthresh=.08, vmin=-6, vmax=6))
    ax.set_title(title, weight='bold', color='#15314a')
    ax.set_xlabel(f'Energy  {energy:.4f}')
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
fig.colorbar(im, cax=fig.add_axes([.31,.165,.38,.028]), orientation='horizontal',
             ticks=[-5,-1,-.1,0,.1,1,5], format='%g')
fig.text(.5,.043,'Signed charge per log radius and normalized solid angle   |   Red is negative, blue is positive   |   Equal spatial scales',
         ha='center', color='#15314a')
fig.savefig(Path(sys.argv[1])/'shapes.png', dpi=150)
