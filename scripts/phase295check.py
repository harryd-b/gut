"""Independent flux checks and compact visual summary."""
from phase295 import out,np,save,Dipole
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
def read(name):
    return np.genfromtxt(out/(name+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf8').view(np.recarray)
scan=read('scan');m=read('minima');p=read('poles');c=read('candidates')
best=read('least');a=read('continuation');ctrl=read('controls')
assert len(scan)==2088 and len(m)==9
assert max(scan.fluxError)<1e-8 and max(scan.symmetry)<1e-8
assert max(c.error)<1e-8 and min(c.traceNorm[c.isolated==0])>1e-4
assert min(c.traceNorm[c.isolated==1])<1e-10
assert max(abs(m.gamma[:8]/p.gamma[:8]-1))<1e-4
print('flux and symmetry',max(scan.fluxError),max(scan.symmetry))
print('mesh check',max(abs(m.gamma[:8]/p.gamma[:8]-1)),len(c),min(c.traceNorm[c.isolated==0]))
print('control',m.minimum[-1],m.gamma[-1])
print('baseline',m[2])
v=m[2]
obj=Dipole()
D,T,weights=obj.match(v.w,True)
vec=np.array([v.XReal+1j*v.XImag,v.AReal+1j*v.AImag,v.BReal+1j*v.BImag])
inter=[]
for j,name in enumerate(['winding','Maxwell']):
    terms=T[j]*vec
    powers=weights[j]*abs(terms)**2
    total=weights[j]*abs(sum(terms))**2
    inter.append(dict(channel=name,fromX=powers[0],fromA=powers[1],fromB=powers[2],
                      incoherent=sum(powers),coherent=total,ratio=total/sum(powers)))
save('interference',inter)
print(inter)
fig,ax=plt.subplots(1,3,figsize=(13.2,4.6),layout='constrained')
navy='#183453';teal='#087d75';rust='#be5429'
for q in ax:
    q.spines[['top','right']].set_visible(False)
    q.grid(alpha=.18)
    q.set_axisbelow(True)
sub=c[(c.s==.2375)&(c.kappa==.19)&(c.h==.04)&(c.R==60)&(c.isolated==0)]
ax[0].semilogy(sub.w,sub.traceNorm,'o',color=navy,ms=4)
z=sub[np.argmin(sub.traceNorm)]
ax[0].annotate('Smallest open amplitude',xy=(z.w,z.traceNorm),xytext=(.07,.014),arrowprops=dict(arrowstyle='->'))
ax[0].set(xlabel='Frequency in massive-pole units',ylabel='Open boundary norm',title='38 real candidates')
for g,color in zip([.1898,.19,.1902],[teal,navy,rust]):
    t=a[(a.kappa==g)&(a.h==.04)]
    t=t[np.argsort(t.s)]
    ax[1].plot(t.s,t.gamma*1e6,'o-',color=color,ms=3,label=f'κ = {g}')
    b=best[(best.kappa==g)&(best.h==.04)][0]
    ax[1].scatter(b.s,b.gamma*1e6,color=color,s=65,marker='D')
ax[1].set(xlabel='Massless share s',ylabel='Amplitude decay rate × 10⁶',title='The minimum moves with gravity')
ax[1].legend(frameon=False,fontsize=9)
f=ctrl.EMfraction[-1]
ax[2].barh(['Winding','Maxwell'],[1-f,f],color=[navy,teal],height=.47)
for i,t in enumerate([1-f,f]):ax[2].text(t+.025,i,f'{100*t:.1f}%',va='center')
ax[2].set(xlim=(0,1.14),xlabel='Fraction of open flux',title='Leakage at s = 0.2375')
fig.suptitle('Phase 295    |    Coupled axial dipole radiation',color=navy,weight='bold',fontsize=15)
fig.savefig(out/'radiation.png',dpi=145)
