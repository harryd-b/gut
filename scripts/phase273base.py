from phase272base import root as previous,read
import numpy as np
root=previous.parent/'phase273'
root.mkdir(exist_ok=True)
def save(name,header,rows):
    np.savetxt(root/(name+'.csv'),rows,header=header,delimiter=',',comments='',fmt='%.15g')

def strip(L=5):
    links=[(2*i,2*i+1) for i in range(L)]
    P=np.zeros((L-1,3*L-2),dtype='b')
    for i in range(L-1):
        links.extend([(2*i,2*i+2),(2*i+1,2*i+3)])
        P[i,[i,i+1,L+2*i,L+2*i+1]]=[-1,1,1,-1]
    return links,P
