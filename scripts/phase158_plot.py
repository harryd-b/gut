"""Plot two preimage circles and the scale-optimized deformation energy."""
import csv
from pathlib import Path
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

out = Path(sys.argv[1])
with (out/'shape.csv').open() as f:
    rows = [r for r in csv.DictReader(f) if r['order']=='48']
fig, (left,right) = plt.subplots(1,2,figsize=(10,4.7))
fig.subplots_adjust(left=.025,right=.955,top=.72,bottom=.22,wspace=.25)
fig.text(.045,.908,'A linked field can still lower its energy',size=19,weight='bold',color='#162f47')
fig.text(.045,.826,'One unit of Hopf linking survives the deformation. The round trial shape is away from the energy minimum.',size=10)
t = np.linspace(0,2*np.pi,801)
blue = np.array([np.cos(t),np.sin(t),0*t])
red = np.array([1+np.sqrt(2)*np.cos(t),-np.sin(t),np.sin(t)])
colors = ['#176393','#bb4a18']
for i,line in enumerate((blue,red)):
    x,y,z = line
    u = (y-z)/np.sqrt(2)
    depth = (y+z)/np.sqrt(2)
    xy = np.array([x,u]).T
    segments = np.stack((xy[:-1],xy[1:]),axis=1)
    for sign,level in ((0,1),(1,5)) if i==0 else ((0,3),):
        chosen = segments[depth[:-1]>.2] if sign else segments
        for width,color,k in ((13,'white',level),(8,colors[i],level+1)):
            if sign and width==13:
                chosen = segments[depth[:-1]>.4]
            elif sign:
                chosen = segments[depth[:-1]>.2]
            left.add_collection(LineCollection(chosen,colors=color,linewidths=width,
                                                capstyle='round',zorder=k))
left.set(xlim=(-1.3,2.7),ylim=(-1.65,1.65),aspect='equal')
left.axis('off')
left.set_title('Two directions of the same field',fontsize=12,weight='bold')
for i,name in enumerate(('Points with n = −z','Points with n = +x')):
    fig.text(.055+.196*i,.115,name,color=colors[i],size=10)
x = np.linspace(.84,1.065,400)
energy = lambda r: 32*np.pi**2*np.sqrt((2*r+1/r)*(3/r+2*r)/15)
r0 = (.75)**.25
right.plot(x,energy(x),color='#123754',lw=2.5)
for u,name,offset,color in [(r0,'Minimum at 0.931',(-55,18),'#137361'),(1,'Round',(7,-2),colors[1])]:
    right.scatter([u],[energy(u)],s=60,color=color,zorder=3)
    right.annotate(name,(u,energy(u)),xytext=offset,textcoords='offset points',color=color,size=10)
subset = [r for r in rows if .84<float(r['axial_ratio'])<1.065]
right.scatter([float(r['axial_ratio']) for r in subset],[float(r['energy']) for r in subset],
              s=20,color='#123754')
right.set_title('Energy after optimizing size',fontsize=12,weight='bold')
right.set(xlabel='Axial stretch relative to width',ylabel='Energy in model units',ylim=(314.8,318.1))
right.spines[['top','right']].set_visible(False)
right.grid(axis='y',alpha=.2)
fig.text(.045,.028,'The minimum is restricted to scale and axial stretch. The model supplies no conversion to electron mass.',size=9)
fig.savefig(out/'shape.png',dpi=150)
plt.close(fig)
