"""Transverse magnetic dipole response in a prescribed static metric."""
from phase284base import *
from scipy.linalg import eigh_tridiagonal,solve_banded
from math import pi

def response(label,geometry,R,n,store=False):
    s=cases[label]
    Y=np.linspace(np.log(.001),np.log(R),n+1)
    dy=Y[1]-Y[0]
    y=Y[1:-1];r=np.exp(y)
    F,u,*_=fields(load(label),y)
    def metric(x):
        if geometry=='flat':return np.ones_like(x),np.ones_like(x)
        ref=label if geometry in ('own','lapse','spatial') else geometry
        _,_,_,_,N,A,_=fields(load(ref),x)
        lapse=A*np.sqrt(N)
        if geometry=='lapse':N=np.ones_like(N)
        if geometry=='spatial':lapse=np.ones_like(N)
        return lapse/np.sqrt(N),N
    A,N=metric(y)
    mid=(Y[1:]+Y[:-1])/2
    am,nm=metric(mid)
    p=am*nm/np.exp(mid)/dy**2
    M=r/(A*N)
    b=-p[1:-1]/np.sqrt(M[:-1]*M[1:])
    src=qp(F)*u*np.sqrt(dy/(6*pi*M))
    probes={'rotation':src,'taper':src/(1+r*r)}
    spec=[];rows=[]
    for mass,share in [(0,s),(1,1-s)]:
        d=(p[:-1]+p[1:]+A*(2/r+mass*r))/M
        e,U=eigh_tridiagonal(d,b,lapack_driver='stemr')
        assert min(e)>0
        for probe,j in probes.items():
            f=np.sqrt(share)*j
            weights=(U.T@f)**2
            check=abs(weights.sum()/(f@f)-1)
            row=dict(branch=label,geometry=geometry,R=R,n=n,mass=mass,probe=probe,
                     minFrequency=np.sqrt(e[0]),norm=f@f,poleFraction=weights[0]/sum(weights))
            for z,k0 in [(0,'static'),(.5,'half'),(1.,'unit')]:
                val=np.sum(weights/(e+z*z))
                exact=f@solve_banded((1,1),np.vstack([np.r_[0,b],d+z*z,np.r_[b,0]]),f)
                check=max(check,abs(val/exact-1))
                row[k0]=val
            row['error']=check
            assert check<1e-7,(row,check)
            rows.append(row)
            if store and probe=='rotation':
                spec.extend(dict(branch=label,mass=mass,mode=i+1,omega=np.sqrt(ev),weight=w,static=w/ev)
                            for i,(ev,w) in enumerate(zip(e,weights)))
    return rows,spec

if __name__=='__main__':
    rows=[];spec=[]
    for label in cases:
        for R,n in [(20,450),(20,900),(40,900),(40,1800)]:
            data,z=response(label,'own',R,n,n==1800)
            rows+=data;spec+=z
        for geometry in ['flat','lapse','spatial']+({'A':['B'],'B':['A']}.get(label,[])):
            rows+=response(label,geometry,40,900)[0]
        print(label,'complete',flush=True)
        save('modes',rows);save('spectrum',spec)
    sums=[]
    for a,b in zip(rows[::4],rows[2::4]):
        for i in [0,1]:
            x,y=rows[rows.index(a)+i],rows[rows.index(b)+i]
            t={k:x[k] for k in ('branch','geometry','R','n','probe')}
            for key in ['static','half','unit','norm']:
                t[key]=x[key]+y[key]
                t[key+'Massive']=y[key]/t[key]
            sums.append(t)
    save('response',sums)
