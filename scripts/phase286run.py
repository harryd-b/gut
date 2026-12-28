"""Run from the repository root with Node and Python available."""
import sys
from subprocess import run
from concurrent.futures import ThreadPoolExecutor
def stage(name):
    run([sys.executable,'-B','scripts/phase'+name+'.py'],check=True)
def evolve(job):
    n,eps,s=job
    run(['node','scripts/phase285.cjs',str(n),str(eps),'400','0','1','long',str(s)],check=True)
stage('285seed')
stage('286seed')
jobs=[(n,.001,s) for n in (160,100) for s in (24,25,26)]+[(100,.00025,25)]
with ThreadPoolExecutor(4) as pool:
    list(pool.map(evolve,jobs))
stage('286check')
stage('286plot')
