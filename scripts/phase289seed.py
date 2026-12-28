"""Prepare compact data from the two outgoing modes. Time convention exp(-i omega t)."""
from phase288pole import find,background,fields,previous,np,json
from scipy.interpolate import CubicSpline
from concurrent.futures import ProcessPoolExecutor
folder=previous.parent/'phase289'
folder.mkdir(exist_ok=True)
center=23.7023
shares=[23.5,23.6,center,23.8,23.9]
def seed(p,destination=folder,extent=22,meshes=None):
    for n in (meshes or ([60,100] if p in (center,23.75) else [60])):
        x=np.arange(1,extent*n+1)/n
        r=x+6*(x-np.arctan(x))
        F,u,V,h,N,A,hy=fields(background(p),np.log(np.minimum(r,80)))
        F*=np.minimum(1,80/r)**2
        data=dict(grid=x.tolist(),F=(F-np.pi).tolist(),Z=(h/r**2).tolist())
        # Flat through 24, smooth cosine taper to zero at 44.
        t=np.clip((r-24)/20,0,1)
        window=(1+np.cos(np.pi*t))/2
        for label,guess in [('low',.318+.068*(p-center)-.0006j),('high',.953-.018j)]:
            dx=.0025
            X,Y,om=find(p,1,dx,48,guess,vector=True)
            Y[:,1]/=np.sqrt(1-p/100)
            Y/=X[:,None]
            if label=='low':Y/=Y[np.argmax(abs(Y[:,0])),0]
            else:Y/=Y[round(2/dx)-1,1]
            y=CubicSpline(X,Y)(np.minimum(r,48))*window[:,None]
            state=np.column_stack([y,-1j*om*y/(A*N)[:,None]])
            data[label]=dict(freq=om.real,decay=-om.imag,real=state.real.T.tolist(),imag=state.imag.T.tolist())
        (destination/f'seed{n}_{p}.json').write_text(json.dumps(data))
if __name__=='__main__':
    with ProcessPoolExecutor(4) as pool:list(pool.map(seed,shares))
