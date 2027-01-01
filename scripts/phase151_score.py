"""Phase 151 numerical controls. Run from repo root with assertions on."""
import csv, sys, json, hashlib, math
from pathlib import Path
import numpy as np
import mpmath as mp
from phase134_mass import rows as original
from phase126_shapes import shapes

sources=['data/'+s+'.csv' for s in ('phase134','phase137','phase141_levels','phase141_runs',
    'phase147/summary','phase148/dev','phase149/dev_response','phase150/dev_results')]+[
    'scripts/'+s+'.py' for s in ('phase134_mass','phase126_shapes','phase131_geometry','phase151_score','phase151_plot')]+[
    'phases/phase151-plan.md','phases/phase151-freeze.md']
manifest=Path('phases/phase151-inputs.json')
m=[.51099895000,105.6583755,1776.93]
dm=[.00000000015,.0000023,.09]
names=['length','length2','lambda','sqrt_lambda','distance_rate']

def hashes():
    return {s:hashlib.sha256(Path(s).read_bytes().replace(b'\r\n',b'\n')).hexdigest() for s in sources}


def read(name):
    with open('data/'+name+'.csv',encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def write(folder,name,header,rows):
    with (folder/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def lengths(delta):
    with mp.workdps(70):
        widths=[(1+mp.mpf(str(d)))*mp.pi/4 for d in delta]
        R=mp.findroot(lambda x:sum(mp.atan(1/(x*mp.tan(w/2))) for w in widths)-mp.pi/2,(2,6))
        t,u=[mp.atanh(mp.sqrt(1-1/R**2)*mp.cos(w/2)) for w in widths[:2]]
        D=(mp.sinh(u)*mp.sin((widths[0]+widths[1])/2))**2
        return np.array([float(2*mp.acosh(abs((1+D)*mp.cosh(t)-D*mp.cosh((2*k-1)*t)))) for k in range(1,5)])


def checks(out):
    storage={(r['shape'],int(r['k'])):r for r in read('phase134')}
    rows=list(original())
    assert len(rows)==len(storage)==52
    ls={}
    kin=[]
    for s,delta in shapes():
        L=lengths(delta)
        ls[s]=L
        for word,k,*nums in rows:
            if word!=s:
                continue
            assert np.allclose(nums,[float(x) for x in list(storage[s,k].values())[2:]],rtol=0,atol=1e-8)
            assert abs(L[k-1]-nums[0])<1e-8
            kin.append([s,k,L[k-1],nums[0],abs(L[k-1]-nums[0]),nums[5]/nums[3]-1,nums[6]/nums[4]-1])
    write(out,'lengths','shape k independent original delta linear_inertia_error quadratic_inertia_error',kin)
    levels={(r['shape'],int(r['rank'])):r for r in read('phase141_levels')}
    runs={(r['shape'],r['mesh']):np.array([float(r['L'+str(j)]) for j in range(1,5)]) for r in read('phase141_runs')}
    mesh=[]
    for s in ls:
        v=runs[s,'7']
        err=np.maximum(1e-8,np.maximum(abs(v-runs[s,'6']),abs(v-runs[s,'7L'])))
        for j in range(4):
            row=levels[s,j+1]
            assert abs(float(row['lambda'])-v[j])<1e-10
            assert abs(float(row['resolution'])-err[j])<1e-10
            assert abs(float(row['b'])-math.sqrt(v[j]-.25))<1e-10
            mesh.append([s,j+1,*[runs[s,d][j] for d in ('4','5','6','6L','7','7L')],err[j],row['parity'],row['cluster'],row['converging']])
        runs[s,'err']=3*err
    write(out,'levels','shape rank d4 d5 d6 d6L d7 d7L resolution parity cluster converging',mesh)
    return ls,runs


def spectra(out,ls):
    state=read('phase137')
    matrices=[]
    for s in ls:
        group=sorted([r for r in state if r['shape']==s],key=lambda r:int(r['word']))
        assert len(group)==4
        for prep in ('fixed','dilated'):
            v=np.sqrt([float(r[prep+'_level1_probability']) for r in group])
            assert min(v)>0
            P=np.outer(v,v)
            eig=np.linalg.eigvalsh(P)
            assert sum(eig>eig[-1]*1e-10)==1
            for i in range(4):
                matrices.append([s,prep,i+1,*P[i],eig[-1],max(abs(eig[:-1]))])
    write(out,'overlaps','shape profile k p1 p2 p3 p4 leading residual',matrices)
    means=[r for r in read('phase147/summary') if r['shape']=='O' and r['field']=='0' and r['probe']=='1']
    access=[r for r in read('phase148/dev') if r['kind']=='mean' and r['setting']=='0' and r['n']=='256']
    clock=[r for r in read('phase149/dev_response') if r['n']=='256' and r['cut']=='24']
    assert abs(float(means[0]['contrast']))>1e-6 and np.ptp([float(r['direct']) for r in access])<1e-10
    assert np.ptp([float(r['response']) for r in clock])>1
    energy=[]
    for r in read('phase150/dev_results'):
        t=float(r['time'])
        if t<=0:
            continue
        prices=[float(r[k])/t**2 for k in ('line_s2','left_line_s2','rotation_s2')]
        assert prices[1]>prices[0] and float(r['line_fixed'])>=prices[0]
        energy.append([t,*prices,r['line_fixed']])
    write(out,'prices','delay line left_only rotation fixed_shape',energy)


def ratios(v,err):
    lo,hi=v-err,v+err
    assert min(lo)>0
    return v/v[0],lo/hi[0],hi/lo[0]


def index(r,l,h):
    assert l[1]>1
    return math.log(r[2])/math.log(r[1]),math.log(l[2])/math.log(h[1]),math.log(h[2])/math.log(l[1])


def score(out):
    assert hashes()==json.loads(manifest.read_text())
    out.mkdir(exist_ok=True,parents=True)
    ls,runs=checks(out)
    spectra(out,ls)
    R,L,H=ratios(np.array(m),np.array(dm))
    observed=index(R,L,H)
    def values(s,law,d='7'):
        if law<2:
            x,e=ls[s],np.full(4,1e-8)
        else:
            x,e=runs[s,d],runs[s,'err']
        f=[lambda x:x,np.square,lambda x:x,np.sqrt,lambda x:np.sqrt(x-.25)][law]
        y=f(x)
        return y,np.maximum(f(x+e)-y,y-f(x-e))
    records=[]
    power=[]
    for s in ls:
        x=index(*ratios(ls[s],1e-8))
        power.append([s,*x,*observed,int(x[1]<=observed[2] and observed[1]<=x[2])])
        for law,name in enumerate(names):
            v,err=values(s,law)
            ref,referr=values('O',law)
            r,l,h=ratios(v,err)
            prev,_=values(s,law,'6')
            change=abs(prev/prev[0]/r-1)
            for i in range(4):
                fixed=m[0]*v[i]/ref[0]
                fixed_l=(m[0]-dm[0])*(v[i]-err[i])/(ref[0]+referr[0])
                fixed_h=(m[0]+dm[0])*(v[i]+err[i])/(ref[0]-referr[0])
                match=['']*7
                if i in (1,2):
                    match=[R[i],L[i],H[i],r[i]/R[i]-1,R[i]/r[i],int(h[i]>=L[i] and l[i]<=H[i]),int(fixed_h>=m[i]-dm[i] and fixed_l<=m[i]+dm[i])]
                records.append([s,name,i+1,v[i],r[i],l[i] if i else 1,h[i] if i else 1,change[i],int(change[i]<.01),m[0]*r[i],fixed,fixed_l,fixed_h,*match])
    write(out,'models','shape law rank raw ratio lower upper refinement stable local_MeV O_scale_MeV O_low O_high target target_low target_high fractional_error observed_over_model ratio_overlap O_scale_overlap',records)
    write(out,'powers','shape index lower upper observed observed_low observed_high overlap',power)
    print('targets',R,'rows',len(records),'unstable',sum(1-r[8] for r in records))
    print('index',observed,'range',min(r[1] for r in power),max(r[1] for r in power),'overlap',sum(r[-1] for r in power))
    for law in names:
        for i in (2,3):
            a=[r for r in records if r[1]==law and r[2]==i]
            print(law,i,'O',a[0][4],a[0][9],'max',max(r[4] for r in a),'overlaps',sum(r[-2] for r in a),sum(r[-1] for r in a))


if __name__=='__main__':
    if sys.argv[1]=='freeze':
        with manifest.open('x') as f:
            json.dump(hashes(),f,indent=2)
            f.write('\n')
    else:
        score(Path(sys.argv[1]))
