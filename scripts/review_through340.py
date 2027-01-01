"""Audit the archived snapshot through 340. No numerical phase solver is imported."""
import csv
import io
from pathlib import Path
import re
import subprocess
from collections import defaultdict
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'reviews' / 'through340'
OUT.mkdir(exist_ok=True)
REV = 'debda45'
PORTABLE = ["phase220-uv.md","phase221-current.md","phase222-energy.md","phase223-locality.md","phase224-winding.md","phase225-geometry.md","phase226-internal.md","phase227-winding.md","phase228-flux.md","phase229-clock.md","phase230-lift.md","phase231-running.md","phase232-spectrum.md","phase233-spin.md","phase234-core.md"]


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT).decode('utf-8-sig')


def table(phase, name):
    return list(csv.DictReader(io.StringIO(git('show', f'{REV}:data/phase{phase}/{name}.csv'))))


def save(name, header, rows):
    with (OUT/name).open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(header)
        writer.writerows(rows)


def inventory():
    tree = git('ls-tree','-r','--name-only',REV).splitlines()
    docs, code, data = defaultdict(list), defaultdict(list), defaultdict(list)
    for path in tree:
        m = re.match(r'(phases|scripts|data)/phase(\d+)',path)
        if not m:
            continue
        i = int(m[2])
        if m[1]=='phases' and path.endswith('.md'):
            docs[i].append(path)
        if m[1]=='scripts':
            code[i].append(path)
        if m[1]=='data':
            data[i].append(path)
    rows = []
    for i in range(1,341):
        source = 'tracked'
        if i<3:
            source = 'no standalone numbered report'
        elif i==219:
            source = 'plan only. See 283'
        elif 220<=i<=234:
            source = 'saved report reviewed separately. '+PORTABLE[i-220]
        rows.append([i,source,len(docs[i]),len(code[i]),len(data[i]),' | '.join(docs[i])])
    save('coverage.csv',['phase','source','documents','scripts','data_files','paths'],rows)
    print(git('rev-parse',REV).strip(),len(tree),'tracked',sum(r[2] for r in rows),
          'phase documents',sum(bool(r[2]) for r in rows),'numbered slots')
    print('No tracked numbered markdown:',[r[0] for r in rows if not r[2]])


def checks():
    results = []
    def test(label,value,low,high):
        assert low<=value<=high,(label,value)
        results.append([label,value,low,high])
    S = np.array([[1 if x=='+' else -1 for x in r['pattern']]
                  for r in table(329,'signs')],int).T
    B = np.array([[int(v) for v in r.values()] for r in table(333,'basis')])
    test('329 full rank',np.linalg.matrix_rank(S),7,7)
    test('329 neutral rank',np.linalg.matrix_rank(S[:,1:]),6,6)
    test('333 kernel max residual',np.max(abs(S@B.T)),0,0)
    test('333 free coordinate identity',np.max(abs(B[:,7:]-np.eye(4))),0,0)
    c = np.sign(S.T@S[:,1])
    test('333 aligned collapse residual',max(abs(S@c-4*S[:,1])),0,0)
    far = [r for r in table(314,'exterior') if float(r['R'])==64]
    test('314 far controls',len(far),11,11)
    test('314 far force versus assigned share',max(abs(float(r['forceCoefficient'])-
         4*np.pi*float(r['farInput'])) for r in far),0,2.1e-11)
    modes = [r for r in table(335,'curvatures') if int(r['outer'])==80]
    test('335 variants',len(modes),9,9)
    test('335 least relaxed shift',min(float(r['relaxed_shift']) for r in modes),.027,.028)
    a = table(335,'separation')[-1]
    core,single = float(a['bound']),float(a['isolated_primary'])
    test('335 fractional drop vs isolated',1-core/single,.0846,.0847)
    test('335 fractional excess vs bound',single/core-1,.0924,.0926)
    y = table(336,'curve')
    d,m = [np.array([float(r[k]) for r in y]) for k in ('D','mass')]
    test('336 positive intervals',sum(np.diff(m)>0),25,25)
    test('336 curvature vs 335',abs(2*(m[1]-m[0])/d[1]**2-float(modes[0]['relaxed_shift'])),0,2e-6)
    test('336 largest mean force',max(np.diff(m)/np.diff(d)),.00919,.00921)
    cases = {r['preparation']:r for r in table(337,'relaxation') if r['tail']=='1' and r['n']=='301'}
    test('337 free solution spread',np.ptp([float(cases[t]['mass']) for t in
         ['absent','disturbed','displaced','released']]),0,1e-10)
    test('337 discrepancy vs 333',abs(float(cases['absent']['mass'])-core),0,2e-7)
    test('337 fixed primary gain',single-float(cases['fixed_primary']['mass']),.009,.0091)
    test('337 fixed primary gain fraction of total',(single-float(cases['fixed_primary']['mass']))/(single-core),.68,.69)
    test('338 alias K',max(float(r['generator_distance']) for r in table(338,'alias')),0,1e-12)
    test('338 full state distance drift',max(abs(float(r['distance_to_target'])-1)
         for r in table(338,'flow')),0,1e-11)
    test('339 pair gain identity',max(abs(float(r['impulse_gain'])-np.cosh(2*float(r['squeeze'])))
         for r in table(339,'pairs')),0,1e-11)
    rows = table(340,'controls')
    for probe in ('visible','hidden','vector'):
        group = [r for r in rows if r['probe']==probe and float(r['occupation'])==0]
        test('340 '+probe+' uniform gap range',np.ptp([float(r['gap']) for r in group]),0,1e-11)
        test('340 '+probe+' single-mode identity',max(abs(float(r['gap'])*float(r['modular_inertia'])-
             np.sqrt(float(r['P'])/float(r['X']))) for r in group),0,1e-12)
    st = table(340,'stress')[-1]
    G,E,B = [float(st[k]) for k in ['gradient','electric','proca']]
    test('340 virial residual',abs(-G+E+3*B),0,2e-10)
    test('340 inferred mass difference',abs(float(st['weak_weight'])-float(st['boost_inertia'])-
         2*(-G+E+3*B)/3),0,1e-14)
    save('checks.csv',['check','value','lower_inclusive','upper_inclusive'],results)
    print(len(results),'checks passed. Bounds are retrospective consistency checks.')


if __name__=='__main__':
    inventory()
    checks()
