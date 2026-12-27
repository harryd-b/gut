"""Spectra, flux-weighted energy moments, and zero-point inference."""
from phase257cde import np,save,out


def estimate(x):
    return np.mean(x),np.std(x,ddof=1)/np.sqrt(len(x))


def analyze():
    raw=np.genfromtxt(out/'chains.csv',names=True,delimiter=',')
    assert len(raw)==256 and len(set(raw['seed']))==128
    previous=np.genfromtxt(out.parent/'phase256'/'coefficients.csv',names=True,delimiter=',')
    spectra=[];powers=[];tests=[]
    for a in (1,2):
        modes=[]
        for L in (8,12,16,24):
            rows=raw[(raw['L']==L)&(raw['a']==a)]
            assert np.all(rows['chain']==np.arange(16).repeat(2))
            n=rows['samples'].reshape(16,2)
            def avg(name):
                return np.average(rows[name].reshape(16,2),axis=1,weights=n)
            mobility=avg('mobility')
            for m in range(1,5):
                k=2*np.sin(np.pi*m/L)
                spec=avg('S'+str(m))
                halves=rows['S'+str(m)].reshape(16,2)
                mean,se=estimate(spec)
                moment=k**2*mobility/spec
                z=k/(2*spec)
                spectra.append([a,L,m,k,n.sum(),*estimate(avg('W')),*estimate(mobility),mean,se,
                                *halves.mean(axis=0),*estimate(moment),*estimate(z),k/(8*np.pi*mean)])
                if m==1:
                    base=spec
                    modes.append((k,spec,moment))
                if m==2 and L>=16:
                    ratio=k/(2*np.sin(np.pi/L))*base/spec
                    pair=previous[(previous['L']==L)&(previous['minimum']==2)][0]
                    tests.append([a,L,*estimate(spec/base),*estimate(ratio),2*np.sin(np.pi/L)/(8*np.pi*base.mean()),
                                  k/(8*np.pi*mean),pair['pair_coeff'] if a==2 else np.nan])
        x=np.log([t[0] for t in modes])
        for label,j in [('structure',1),('moment',2)]:
            values=np.array([t[j] for t in modes])
            for start in (0,1):
                slope=np.polyfit(x[start:],np.log(values[start:].mean(axis=1)),1)[0]
                rng=np.random.default_rng(257)
                boot=np.array([v[rng.integers(0,16,(2000,16))].mean(1) for v in values[start:]])
                slopes=np.polyfit(x[start:],np.log(boot),1)[0]
                powers.append([a,label,(8,12)[start],slope,np.std(slopes),*np.quantile(slopes,[.025,.975])])
    save('spectra','a L m k samples W W_se rate rate_se S S_se half1 half2 moment moment_se z_mean z_se inferred',spectra)
    save('powers','a metric min_L power bootstrap_se lo hi',powers)
    save('inversion','a L S_ratio S_ratio_se z_ratio z_ratio_se inferred1 inferred2 pair256',tests)


if __name__=='__main__':
    analyze()

    # Additional diagnostics: one exact local Gaussian family and a
    # thermal comparison with a fixed static coefficient z/T=1/v.
    def comparisons():
        data=np.genfromtxt(out/'spectra.csv',delimiter=',',names=True)
        v=np.genfromtxt(out.parent/'phase256'/'extension'/'vacuum_summary.csv',delimiter=',',names=True)[-1]['v']
        for row in data[(data['L']==24)&(data['a']==2)]:
            k=row['k']
            # Local H=1/2 [z D^2 + gamma (curl D)^2/(4v^2) + gamma (curl A)^2].
            for z,gamma in ((0.,1.),(.5,2.),(1.,1.),(2.,.5)):
                u=z+gamma*k*k/(4*v*v)
                b=gamma*k*k
                G=np.array([[0,u],[-b,0]])
                omega=max(abs(np.linalg.eigvals(G)))
                S=b/(2*omega)
                np.testing.assert_allclose(G@G,-np.eye(2)*omega**2,atol=1e-12)
                if z==0: np.testing.assert_allclose(S,v)
                yield k,z,gamma,omega,S,z/(4*np.pi),row['S']
    save('gaussian','k z gamma omega variance static_coefficient observed',comparisons())

    def thermal():
        data=np.genfromtxt(out/'spectra.csv',delimiter=',',names=True)
        v=np.genfromtxt(out.parent/'phase256'/'extension'/'vacuum_summary.csv',delimiter=',',names=True)[-1]['v']
        for row in data[(data['L']==24)&(data['a']==2)]:
            k=row['k']
            for T in (.25,1.,4.,16.):
                z=T/v
                S=k/(2*z*np.tanh(k/(2*T)))
                yield k,T,z,S,row['S'],S/v,z/(4*np.pi*T),z/(4*np.pi)
    save('thermal','k T z variance observed S_over_v cost_coefficient energy_coefficient',thermal())
