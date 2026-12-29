"""Retrospective audit. Read the frozen Phase 308 tree without modifying it."""
from pathlib import Path
from io import BytesIO
from sympy import Matrix
import csv
import re
import subprocess
from collections import defaultdict
import numpy as np
from scipy.optimize import brentq
from scipy.special import exp1
from scipy.integrate import quad

root = Path(__file__).resolve().parents[1]
out = root/'data'/'phase309'
out.mkdir(parents=True, exist_ok=True)
revision = '759a85d4a787cb016ffb0bcdf0128cd202d598c4'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=root)


def save(name, rows):
    with (out/(name+'.csv')).open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)


def inventory():
    files = git('ls-tree','-r','--name-only',revision).decode().splitlines()
    docs = [f for f in files if f.lower().endswith('.md')]
    refs = ''.join(revision+':'+f+'\n' for f in docs).encode()
    batch = subprocess.run(['git','cat-file','--batch'],input=refs,cwd=root,
                           stdout=subprocess.PIPE,check=True).stdout
    rows, phases = [], defaultdict(list)
    offset = 0
    for f in docs:
        end = batch.index(b'\n',offset)
        oid,kind,size = batch[offset:end].split()
        assert kind==b'blob'
        content = batch[end+1:end+1+int(size)].decode('utf-8-sig',errors='replace')
        offset = end+2+int(size)
        match = re.match(r'phases/phase(\d+)',f)
        n = int(match[1]) if match else 0
        if n:
            phases[n].append(f)
        terms = [r'fine[- ]structure|137\.03|1/137',r'\balpha\b|α',
                 r'charge|winding|electromagnetic|Maxwell|Gauss\b|coupling|flux',
                 r'irreducib|selection|GAP-N7|prime\b']
        hits = [' '.join(str(i) for i,line in enumerate(content.splitlines(),1)
                         if re.search(pattern,line,re.I)) for pattern in terms]
        rows.append(dict(phase=n or '',file=f,blob=oid.decode(),fineLines=hits[0],
                         alphaLines=hits[1],physicsLines=hits[2],selectionLines=hits[3]))
    save('documents',rows)
    print('Markdown, phase docs, explicit fine hits:',len(rows),sum(map(len,phases.values())),
          sum(bool(r['fineLines']) for r in rows))
    print('Absent phase numbers:',sorted(set(range(1,309))-set(phases)))
    archive = 'phase220-uv.md phase221-current.md phase222-energy.md phase223-locality.md phase224-winding.md phase225-geometry.md phase226-internal.md phase227-winding.md phase228-flux.md phase229-clock.md phase230-lift.md phase231-running.md phase232-spectrum.md phase233-spin.md phase234-core.md'.split()
    for f in archive:
        phases[int(f[5:8])].append('external/'+f)
    save('coverage',[dict(phase=i,records=' | '.join(phases[i])) for i in range(1,309)])


def table(file):
    return list(csv.DictReader(git('show',revision+':data/'+file+'.csv').decode().splitlines()))


def locality():
    with np.load(BytesIO(git('show',revision+':data/phase125/Amax.npz'))) as f:
        r = f['readings'][:12].astype(int)
        A = abs(r@f['omega'].astype(int)@r.T)
    assert A.max()==1 and np.all(A.sum(axis=1)==6)
    L = 6*np.eye(12,dtype=int)-A
    absent = np.triu(A==0,1)
    basis = np.zeros((78,12,12),dtype=int)
    for mat,(i,j) in zip(basis,zip(*np.triu_indices(12))):
        mat[i,j] = mat[j,i] = 1
    product = basis@L
    base = np.hstack([basis.sum(axis=2),(product-L@basis).reshape(78,-1)])
    rows = []
    for k,d in [(False,False),(True,False),(False,True),(True,True)]:
        blocks = [base]
        if k:
            blocks.append(basis[:,absent])
        if d:
            blocks.append(product[:,absent])
        rank = Matrix(np.hstack(blocks)).to_DM().rank()
        rows.append(dict(kinetic=k,restoring=d,rank=rank,free=78-rank))
    print(rows)
    assert [r['free'] for r in rows]==[30,6,6,0]
    save('locality',rows)


def exchange():
    rows = []
    q = np.array([1.,0.])
    M = np.diag([0.,1.])
    for row in table('phase283/compact'):
        if row['test']!='kinetic':
            continue
        c = float(row['c'])
        K = np.linalg.inv([[1,c],[c,1]])
        s = 1-c*c
        assert abs(float(row['residue'])-s)<1e-8
        assert np.allclose(np.sort(np.linalg.eigvals(np.linalg.solve(K,M))),[0,1])
        for x in (.01,.5,1.,10.):
            for B in (np.eye(2),np.array([[1.,2.],[0.,1.]])):
                source = B.T@q
                response = source@np.linalg.solve(B.T@(x*K+M)@B,source)
                assert abs(response-(s/x+(1-s)/(x+1)))<1e-8
        rows.append(dict(route=283,input=c,fraction=s,observed=float(row['residue'])))
    for row in table('phase307/cores'):
        if float(row['outer'])==80:
            s = float(row['s'])
            assert abs(float(row['degree'])-1)<1e-5
            rows.append(dict(route=307,input=s,fraction=s,observed=4*np.pi*float(row['alphaModel'])))
    W = float(next(r['W'] for r in table('phase308/volume')
                   if r['n']=='128' and float(r['mass'])==float(r['h'])==0))
    for row in table('phase308/probe'):
        if float(row['k'])==.0001:
            angle = float(row['angle'])
            rows.append(dict(route=308,input=angle,fraction=np.cos(np.deg2rad(angle))**2,
                             observed=W*float(row['residue'])))
    assert all(sum(r['route']==n for r in rows)==count for n,count in [(283,5),(307,4),(308,5)])
    err = max(abs(r['fraction']-r['observed']) for r in rows)
    assert err<1e-6
    print('Max fraction error',err)
    save('exchange',rows)


def bounds():
    # Exploratory refinement of the Phase 233 scalar bound.
    N = 316
    def sharp(z):
        # u=1/(A*s). Threshold endpoints a and a+1 have equal integrand.
        a = brentq(lambda a:a*(a+1)*np.log1p(1/a)-z,1e-13,100.)
        value = exp1(z/(1+a))-exp1(z/a)
        integral = quad(lambda u:np.exp(-z/u)/u,a,a+1,epsabs=1e-12)[0]
        assert abs(integral-value)<1e-8
        return value

    rows = []
    for label,fun in [('232',lambda z:1+exp1(z)),
                      ('233',lambda z:exp1(z)-exp1(1)+np.exp(-1)),('309',sharp)]:
        t = brentq(lambda t:fun(9/(N*t))-t,1.,20.)
        rows.append(dict(phase=label,t=t,inverseCeiling=N*t/(12*np.pi)))
    assert round(rows[0]['inverseCeiling'],2)==48.05
    assert round(rows[1]['inverseCeiling'],2)==39.22
    assert rows[-1]['t']<rows[-2]['t']
    print(rows)
    save('ceilings',rows)


if __name__=='__main__':
    inventory()
    locality()
    exchange()
    bounds()
