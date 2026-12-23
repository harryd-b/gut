"""Direct coordinate check with arbitrary area, shear and null lapse."""
from sympy import Function, Matrix, diff, exp, simplify, symbols

u, v, x, y = coords = symbols('u v x y', real=True)
a, p, q, b = [Function(s)(u, v) for s in 'apqb']
g = Matrix([[0, exp(b), 0, 0], [exp(b), 0, 0, 0],
            [0, 0, exp(a+p), exp(a+p)*q],
            [0, 0, exp(a+p)*q, exp(a-p)+exp(a+p)*q**2]])
inv = g.inv().applyfunc(simplify)
I = range(4)


def christoffel(k, i, j):
    return simplify(sum(inv[k,l]*(diff(g[l,j], coords[i])+diff(g[l,i], coords[j])
                                 -diff(g[i,j], coords[l])) for l in I)/2)


G = {(k,i,j): christoffel(k,i,j) for k in I for i in I for j in I}
for i, s in enumerate((u, v)):
    ric = sum(diff(G[k,i,i], coords[k])-diff(G[k,i,k], s)
              +sum(G[k,i,i]*G[l,k,l]-G[l,i,k]*G[k,i,l] for l in I) for k in I)
    expected = (-diff(a,s,2)+diff(b,s)*diff(a,s)
                -(diff(a,s)**2+diff(p,s)**2+exp(2*p)*diff(q,s)**2)/2)
    if simplify(ric-expected) != 0:
        raise ValueError(s)
    print(s, simplify(ric))
