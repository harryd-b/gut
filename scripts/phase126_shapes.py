"""Deformation family. Angles between successive radii vary in opposite pairs."""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from phase125_generate import generate


def shapes():
    yield "O", np.zeros(4)
    for key, vec in [("A",[1,-1,.35,-.35]), ("B",[1,.4,-.55,-.85])]:
        for t in (-.20,-.08,-.02,.02,.08,.20):
            yield key+("%+d"%round(100*t)), t*np.array(vec)


def polygon(d):
    widths = (1+d)*np.pi/4
    r = brentq(lambda r: np.arctan(1/(r*np.tan(widths/2))).sum()-np.pi/2,1,50)
    angles = np.cumsum(np.r_[0.,widths[:-1]])
    a = np.sqrt(1-r**-2)*np.cos(widths/2)
    c = (1-a*a)**-.5
    w = c*a*np.exp(1j*(angles+widths/2))
    vertices = np.sqrt((r-1)/(r+1))*np.exp(1j*angles)
    vertices = np.r_[vertices,-vertices]
    for j in range(4):
        u = vertices[(j+5)%8]
        assert abs((c[j]*u+w[j])/(w[j].conjugate()*u+c[j])-vertices[j]) < 1e-10
    h = np.eye(4,dtype=np.int16)
    return vertices,(np.tile(c,2),r,np.r_[w,-w],np.vstack([h,-h]))


if __name__ == "__main__":
    import sys
    folder = Path(sys.argv[1])
    folder.mkdir(exist_ok=True)
    for name, d in shapes():
        if "--near" in sys.argv and not name.endswith(("-2","+2")):
            continue
        print(name, flush=True)
        data, lengths = generate(8,float(sys.argv[2]),float(sys.argv[3]),polygon(d)[1])
        np.savez_compressed(folder/(name+".npz"),**data)
