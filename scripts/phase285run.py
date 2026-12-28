"""Reproduce the radial experiments, including rejected trials."""
from subprocess import run
from concurrent.futures import ThreadPoolExecutor
import sys
run([sys.executable,'-B','scripts/phase285seed.py'],check=True)
jobs=['100 .001 400 0 1 long','160 .001 400 0 1 long']
for n in (100,160,240):
    jobs.extend([f'{n} .001 110',f'{n} -.001 45',f'{n} -.001 35 0 2 zoom',f'{n} -.001 35 1 2 zoom alt'])
jobs.extend(['160 0 15','160 0 15 1','160 .001 110 1','160 -.001 45 1','160 .00025 110',
             '160 -.00025 45','160 -.00025 35 0 2 zoom','160 -.001 35 1 2 zoom','160 -.00025 35 1 2 zoom alt'])
def launch(job):
    run(['node','scripts/phase285.cjs',*job.split()],check=True)
with ThreadPoolExecutor(5) as pool:
    list(pool.map(launch,jobs))
run([sys.executable,'-B','scripts/phase285check.py'],check=True)
