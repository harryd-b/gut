# Supplement after the primary analysis

The exploratory L=4 transfer test in transfer.csv favors the periodic
Green function over a fixed linear tension. Freeze the pooled L=4
derivative .036848680002 and its jackknife replicates. Independently
rerun L=6,8,10, add L=12, 16 new chains and floor(60 million / volume)
sweeps per chain. Compare d=L/2 minus d=1. Use unweighted RMS error
over the four longest separations and individual residuals with shared
calibration uncertainty. Do not refit. This tests transfer between
finite cubes, not the infinite-volume force.

Also run z=.0025 to match Phase 260 with the same cutoffs, sizes and
sample counts as the .0005 pilot. Keep the primary results unchanged.
