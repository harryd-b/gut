"""Run dev or fresh with a new output directory. Both use the same fixed device."""
import sys,csv
from pathlib import Path
import numpy as np
from phase150_core import pi, spec, grid, bump, line, ellipk
from phase150_energy import dual,independent
from phase149_response import response,controls
from phase126_shapes import polygon,shapes
from phase134_mass import length


def run(tag,out):
    out.mkdir(exist_ok=True,parents=True)
    if tag=='dev':
        c,r=.35,.1
        delays=[2.**(-j) for j in range(2,11)]
    elif tag=='fresh':
        c,r=.42,.115
        delays=[3.*2.**(-j) for j in range(5,12)]
    else:
        raise ValueError(tag)
    shape=polygon(dict(shapes())['O'])[1]
    L=length([0],shape[0],shape[2])
    assert L>2*(c+r)
    times=np.array([0]+[v for h in delays+[L/(2*pi)] for v in (h,-h)])
    q=.25
    mass,second=independent(c,r)
    print(tag,'mass, second moment',mass,second,flush=True)
    if tag=='dev':
        controls(out,tag,r,times[:3],256)
        ref=response(r,times[:3],-c,.05,128,24,1)
    old={}
    with (out/(tag+'_steps.csv')).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('n cutoff mass_error moment_error pulse_variance_error zero_commutator covariance_error step cutoff_change period_change passed'.split())
        for n in (64,128,256,512):
            V=line(.05,.05,0,n)[0].real
            previous=None
            for cut in (64,128,192,256):
                norm,mass2,m2,var,loss,p,comm,cov,vg=spec(c,r,n,cut,times)
                d=dual(c,r,n,cut//8,times)
                cur=np.column_stack([loss,p,comm,d.reshape(len(times),4)])
                def gap(other):
                    return np.max(abs(cur-other)/np.maximum(1,abs(cur))) if other is not None else None
                step,tail=gap(old.get(cut)),gap(previous)
                period=np.max(abs(d-dual(c,r,n,32,times,320))) if cut==256 else None
                corr=line(.05,.05,-2*c-.02,n)[0].real
                errors=[abs(mass2-mass),abs(m2-second),max(abs(var-V),abs(vg-V))/V,abs(comm[0]),abs(cov-corr)]
                ok=bool(period is not None and step is not None and max(errors)<1e-7 and max(step,tail,period)<1e-8)
                writer.writerow([n,cut,*errors,step,tail,period,int(ok)])
                old[cut]=previous=cur
            print(n,errors,step,tail,period,ok,flush=True)
            if ok and n>=256:
                break
        assert ok
    if tag=='dev':
        assert max(abs(ref-p[:3]))<1e-7
    u,w=grid(n,-.05,.05)
    fixed=np.array([w@(bump(u,.05)[1]**2*f)/2 for f in (np.exp(c-u),np.cosh(u-c))])
    with (out/(tag+'_results.csv')).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('time norm_s line_s2 rotation_s2 left_line_s2 left_rotation_s2 input_response right_phase probability_cos probability_sin energy1_max_gap line_fixed rotation_fixed'.split())
        for i,s in enumerate(times):
            # Receiver Weyl smearing is scaled to one vacuum standard deviation.
            phase=comm[i]/np.sqrt(V)
            prob=np.exp(-.5)*np.array([np.cos(phase)-1,np.sin(phase)])/2
            C=q/np.sqrt(m2) if not s else q*abs(s)/np.sqrt(loss[i]*(2-loss[i]/norm))
            B=d[i].sum(axis=1)
            costs=q*q/(2*B)
            fixed_cost=fixed*(q/p[i])**2 if s else ['','']
            writer.writerow([s,C,*costs,*(q*q/(2*d[i,:,0])),p[i],phase,*prob,abs(s)*np.sqrt(2*B[0]),*fixed_cost])
            if i<3 or i==len(times)-4:
                print(s,C,costs,p[i],phase,prob)
    assert max(abs(p[0]),abs(comm[0]))<1e-7
    diag=[]
    for order in (64,128,256):
        dual(c,r,order,32,[0],diagnostics=diag)
    with (out/(tag+'_modes.csv')).open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow('n generator window B1 B4 B16 B64 B_all line_active_shift'.split())
        writer.writerows(diag)


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]))
