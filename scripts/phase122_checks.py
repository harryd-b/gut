"""Numerical checks on a model cylinder, using only the Python standard library."""
from math import exp, pi, fsum


def bump(x):
    return -exp(-x*x/(1-x*x)) if abs(x) < 1 else 0.0


def descent(n):
    # On [-2,2] x S^3 set g = exp(2u) g_cyl. Both ends are unchanged.
    dx = 4/n
    u = [bump(i*dx-2) for i in range(n)]

    def grad(f, i):
        return (f[i+1]-f[i-1])/(2*dx)

    def scalar(f):
        return [6.0 if i in (0, n-1) else
                6*exp(-2*f[i])*(1-(f[i+1]+f[i-1]-2*f[i])/dx**2-grad(f,i)**2)
                for i in range(n)]

    r = scalar(u)
    def cutoff(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        return exp(-1/x)/(exp(-1/x)+exp(-1/(1-x)))

    phi = [-r[i]*cutoff((1.5-abs(i*dx-2))*4) for i in range(n)]
    assert all(phi[i] == -r[i] for i in range(n) if r[i] <= 0)
    def cost(t):
        v = [a+t*b for a,b in zip(u,phi)]
        return 2*pi**2*dx*fsum(min(0,s)**2*exp(4*w) for s,w in zip(scalar(v),v))

    predicted = -24*pi**2*dx*fsum(exp(2*u[i])*grad(r,i)**2
                                 for i in range(1,n-1) if r[i] < 0)
    dt = 1e-8
    minus, base, plus = cost(-dt), cost(0), cost(dt)
    measured = (plus-minus)/(2*dt)
    assert plus < base < minus
    return measured, predicted, abs(measured/predicted-1)


def neck(T, n=16384):
    # Midpoint integration, smooth step constant outside (1/4,3/4).
    a, b = [], []
    for i in range(n):
        x = 2*(i+0.5)/n - 0.5
        if not 0 < x < 1:
            continue
        z = 1/(1-x) - 1/x
        v = exp(-abs(z))
        h = (1 if z >= 0 else v)/(1+v)
        dh = 2*v/(1+v)**2 * (x**-2 + (1-x)**-2)
        a.append(max(dh/T+h*h-1, 0)**2)
        b.append(dh*dh)
    return 72*pi**2*T*fsum(a)/n, 72*pi**2*fsum(b)/(n*T)


if __name__ == "__main__":
    print("grid, finite difference, predicted derivative, relative error")
    for n in (4096, 16384, 65536):
        measured, predicted, err = descent(n)
        print(n, measured, predicted, err)
    assert err < 0.002
    print("length, transition cost, upper bound")
    prev = float("inf")
    for t in (2, 8, 32, 128, 512):
        cost, bound = neck(t)
        print(t, cost, bound)
        assert 0 < cost <= bound and cost < prev
        prev = cost
