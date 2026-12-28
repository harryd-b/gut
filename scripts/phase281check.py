"""Independent reflection and numerical audit after generating all tables."""
from phase281compare import *
a=solve((5,2,2,8,1))
b=state(5,2,2,8,1)
for k in ['mean','second','escape']:
    np.testing.assert_allclose(a[k][np.isin(np.unique(np.r_[grid,469/1024,470/1024]),grid)],b[k],atol=1e-8,rtol=0)
for k in ['face','spin']:
    np.testing.assert_allclose(a[k],b[k],atol=1e-8,rtol=0)
import ast
for t in read('geometry'):
    if t['scope']!='planned':continue
    c=caseof(t)
    assert [int(state(*c[:2],i,j,1)['states']) for i,j in arms(*c)]==ast.literal_eval(t['armStates'])
    for s in [0,1]:
        for i,j in arms(*c):
            z=state(*c[:2],i,j,s)
            L,W=c[:2]
            assert np.max(abs(z['mean'][:,:W*(L-1)].reshape(65,L-1,W).sum(2)-
                              ((np.arange(L-1)>=i//W)&(np.arange(L-1)<j//W))))<1e-8
q=[t for t in read('quadrature') if t['N']=='64']
def maximum(rows,k):return max(abs(float(t[k])) for t in rows)
assert max(maximum(q,'drift'),maximum(q,'error'))<1e-6
assert maximum(read('terms'),'closure')<1e-7
print('max drift, integration error, energy closure',maximum(q,'drift'),maximum(q,'error'),maximum(read('terms'),'closure'))
diag=read('diagnostics')
print('max residual, restart, minimum gap, overlap',maximum(diag,'res'),maximum(diag,'restart'),
      min(float(t['gap']) for t in diag),min(float(t['overlap']) for t in diag))
for t in read('interventions'):
    if t['group']=='interior':
        print(t['d'],t['mode'],'slope error',t['error'])
print('all diagnostics passed')
