"""Summarise spectra in rank order and track blocks using half-turn parity."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from phase141_solve import system, shapes


def save(file, header, rows):
    with open("data/phase141_"+file+".csv","w",newline="") as out:
        csv.writer(out,lineterminator="\n").writerows([header.split(), *rows])


def basis(v, M):
    L = np.linalg.cholesky(v.T@(M@v))
    return np.linalg.solve(L,v.T).T


def report(folder):
    def read(name, tag):
        return np.load(folder/(name+str(tag)+".npz"))

    data, checks, bands, tracking = [], [], {}, []
    for name,_ in shapes():
        raw = []
        for tag in (4,5,6,'6L',7,'7L'):
            with read(name,tag) as a:
                raw.append(a["val"][1:])
                checks.append([name,tag,*a['checks'],*a["val"]])
        a,b,c,l6,y,l7 = raw
        if name == "O":
            target = 3.83888726
            errors = [max(abs(t[:3]-target)) for t in (a,b,c,y)]
            assert all(np.diff(errors)<0) and sum(abs(y/target-1)<.005)==3
        areas = np.array([checks[i][2] for i in (-6,-5,-4,-2)])
        assert all(np.diff(abs(areas-4*np.pi))<0) and abs(areas[-1]/(4*np.pi)-1)<.005
        e = np.maximum(1e-8,np.maximum(abs(y-c),abs(y-l7)))
        lo,hi = y-3*e,y+3*e
        assert min(lo)>.25
        bands[name] = (y,e)
        with read(name,7) as cache:
            parity = cache['parity'][1:]
        assert min(abs(parity[:16]))>.999
        group, end = 0, 0
        for i in range(16):
            if lo[i]>end:
                group += 1
            end = max(end,hi[i])
            data.append([name,i+1,y[i],e[i],int(abs(y[i]-c[i])<abs(c[i]-b[i])),
                         group,round(parity[i]),*np.sqrt([lo[i]-.25,y[i]-.25,hi[i]-.25])])
        assert lo[16]>max(hi[:13])
    save("runs","shape mesh area seam residual orth "+" ".join(f"L{i}" for i in range(21)),checks)
    save("levels","shape rank lambda resolution converging cluster parity b_low b b_high",data)
    print("nonconverging",[(r[0],r[1]) for r in data if not r[4]])
    # A common value must belong to the union of all candidate bands
    # on each surface, even if we allow arbitrary changes of rank.
    for family in ("A","B","AB"):
        pool = [(0,np.inf)]
        for name,(y,e) in bands.items():
            if name!="O" and name[0] not in family:
                continue
            last = 13 if name=="O" else 16
            pool = [(max(x,l),min(z,h)) for x,z in pool
                    for l,h in zip((y-3*e)[:last],(y+3*e)[:last]) if max(x,l)<=min(z,h)]
        print(family,"surviving common intervals",len(pool))
    for depth in (6,7):
        M = system(np.zeros(4),depth)[1]
        for family in ("A","B"):
            for sign in ("-","+"):
                prev = {}
                for name in ["O"]+[family+sign+str(n) for n in (2,8,20)]:
                    with read(name,depth) as cache:
                        p = cache["parity"][1:17]
                        vec = cache["vec"]
                    for label,par,start,n in [('I',1,0,3),('II',-1,0,4),
                                              ('III',1,3,2),('IV',-1,4,4)]:
                        idx = np.flatnonzero(p*par>.99)[start:start+n]
                        assert len(idx)==n,(name,label,p)
                        u = basis(vec[:,idx],M)
                        if label in prev:
                            old,v = prev[label]
                            sv = np.linalg.svd(v.T@(M@u),compute_uv=False)
                            angle = np.degrees(np.arccos(np.clip(min(sv),0,1)))
                            tracking.append([depth,old,name,label," ".join(map(str,idx+1)),angle])
                        prev[label] = name,u
    save("tracking","depth previous next block ranks largest_angle_deg",tracking)
    for k in ('I','II','III','IV'):
        print(k,max(x[-1] for x in tracking if x[0]==7 and x[3]==k))
    fig,axes = plt.subplots(1,2,figsize=(10,4),sharey=True,layout="constrained")
    for ax,fam in zip(axes,"AB"):
        offsets = [-20,-8,-2,0,2,8,20]
        names = [fam+format(k,'+d') if k else 'O' for k in offsets]
        for i,color in enumerate(['#125c88','#ad5325','#047361']):
            y,e = np.array([bands[n] for n in names])[:,:,i].T
            ax.fill_between(offsets,y-3*e,y+3*e,color=color,alpha=.35)
            ax.plot(offsets,y,'o-',color=color,ms=4,lw=1.6)
        ax.set(title='Family '+fam,xticks=offsets,xlabel='Deformation parameter (%)')
        ax.grid(axis='y',alpha=.25)
    axes[0].set_ylabel('Scalar eigenvalue (curvature units)')
    fig.suptitle('Lowest three positive levels by rank   |   shading shows numerical resolution (±3e)')
    fig.savefig("data/phase141_triplet.png",dpi=160)


if __name__ == '__main__':
    report(Path(sys.argv[1]))
