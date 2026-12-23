"""Cross-check the null constraint, scalar inertia and tidal patterns."""
import csv
from pathlib import Path
import sys
import importlib
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

model = importlib.import_module("phase157")
out = Path(sys.argv[1])


def ricci(k, h):
    # Contract Riemann from differentiated connection for a Fourier wave.
    connection = np.einsum('i,jk->ijk',k,h)
    connection = (connection+connection.swapaxes(0,1)-connection.transpose(1,2,0))/2
    raised = np.einsum('la,ija->lij',model.eta,connection)
    return -np.einsum('l,lij->ij',k,raised)+np.outer(k,np.einsum('llj->j',raised))


def energy(p,a):
    def residual(w):
        k = np.r_[-w,p]
        return np.trace(model.eta@model.symbol(k,model.eta,1,a))
    m = 1/np.sqrt(6*a)
    return brentq(residual,np.sqrt(p@p+.25*m*m),np.sqrt(p@p+4*m*m),xtol=1e-14)


def checks():
    null, inertia = [], []
    for a in (1/24,1/6,2/3):
        mass = energy(np.zeros(3),a)
        for p in (.25,1.,4.):
            k = np.array([-energy(np.array([0.,0.,p]),a),0.,0.,p])
            r = ricci(k,model.eta)
            scalar = np.trace(model.eta@r)
            for d in np.vstack((np.eye(3),-np.eye(3))):
                l = np.r_[1.,d]
                area = l@r@l
                correction = 2*a*(l@k)**2*scalar
                model.require(area>0 and abs(area+correction)<1e-9,(a,k,l))
                null.append([a,p,*d,area,correction,area+correction])
        for h in (.01,.001):
            D = np.eye(3)*h*mass
            T = np.empty((3,3))
            for i,x in enumerate(D):
                for j,y in enumerate(D):
                    if i==j:
                        diff = energy(x,a)+energy(-x,a)-2*mass
                    else:
                        diff = sum(s*t*energy(s*x+t*y,a) for s in (-1,1) for t in (-1,1))/4
                    T[i,j] = diff/(mass*h*h)
            err = np.max(abs(T-np.eye(3)))
            model.require(h>.001 or err<1e-6,T)
            inertia.append([a,h,mass,mass/T[0,0],err])
    model.save(out,'null','a p nx ny nz Ricci_null correction residual',null)
    model.save(out,'inertia','a step rest inertial_x normalized_error',inertia)


def draw():
    with (out/'tidal.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['direction']=='z' and float(r['a'])==1/6]
    fig,ax = plt.subplots(2,3,figsize=(10,6))
    fig.subplots_adjust(left=.17,right=.99,top=.77,bottom=.12,wspace=.04,hspace=.22)
    fig.text(.045,.925,'One spacetime metric, two kinds of wave',fontsize=19,weight='bold',color='#162f47')
    fig.text(.045,.855,'Tidal response at the same frequency in the conditional R + aR² model',fontsize=12)
    for col,(r,title) in enumerate(zip(rows,['Tensor  +','Tensor  ×','Scalar'])):
        color = '#175987' if col<2 else '#a94816'
        ax[0,col].set_title(title,fontsize=14,color=color,weight='bold',pad=8)
        A,B,C,D = [float(r[key]) for key in ('breathing','plus','cross','longitudinal')]
        T = np.array([[A+B,C,0],[C,A-B,0],[0,0,D]])/(float(r['omega'])**2/2)
        for row,indices in enumerate(([0,1],[0,2])):
            a = ax[row,col]
            a.set(aspect='equal',xlim=(-1.5,1.5),ylim=(-1.5,1.5))
            a.axis('off')
            a.add_patch(Ellipse((0,0),2,2,fill=False,ls='--',lw=1.6,color='#939da8'))
            for n in (16,240):
                t = np.linspace(0,2*np.pi,n,endpoint=False)
                ring = np.array([np.cos(t),np.sin(t)])
                deformed = (np.eye(2)+.32*T[np.ix_(indices,indices)])@ring
                if n==16:
                    a.scatter(*deformed,s=19,color=color,zorder=3)
                else:
                    a.fill(*deformed,facecolor=color+'11',edgecolor=color,lw=1.5)
    fig.text(.045,.606,'Across the wave\n(x, y)',fontsize=11,va='center')
    fig.text(.045,.262,'Side projection\n(x, z)',fontsize=11,va='center')
    fig.text(.045,.045,'Wave travels along z. Dashed circles show undisturbed probes. Displacements are exaggerated at one phase.',fontsize=10)
    fig.savefig(out/'response.png',dpi=150)
    plt.close(fig)


if __name__=='__main__':
    checks()
    draw()
