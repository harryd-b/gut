"""Reproduce the registered experiments and exploratory frequency-ratio checks."""
from concurrent.futures import ThreadPoolExecutor
from subprocess import run
import sys
def stage(name):
    run([sys.executable,'-B','scripts/phase288'+name+'.py'],check=True)
def evolve(job):
    run(['node','scripts/phase285.cjs',*job.split()],check=True)
if __name__=='__main__':
    stage('seed')
    stage('pole')
    stage('ratio')
    jobs=[f'80 .0001 300 0 1 pulseZ {p}' for p in (24,25,26,23.7023)]
    jobs+=['120 .0001 300 0 1 pulseZ 25','80 -.00005 300 0 1 pulseZ 25','80 .0001 300 0 1 pulseF 25']
    with ThreadPoolExecutor(4) as pool:list(pool.map(evolve,jobs))
    for name in ('fit','check','plot'):stage(name)
