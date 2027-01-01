from phase271base import root as previous
import numpy as np
root=previous.parent/'phase272'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.14g')
def read(name,path=root):
    return np.genfromtxt(path/(name+'.csv'),names=True,delimiter=',')
