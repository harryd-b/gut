"""Check the Phase 121 collar sequence. Python 3, standard library only."""
from math import cos, sin, pi, exp


def cutoff(x):
    # Logistic of 1/(1-x) - 1/x, extended smoothly by 0 and 1.
    if x <= 0 or x >= 1:
        return (float(x >= 1), 0.0, 0.0)
    y = 1 - x
    z = 1 / y - 1 / x
    t = exp(-abs(z))
    h = (1 if z >= 0 else t) / (1 + t)
    a = t / (1 + t)**2
    dz = y**-2 + x**-2
    return h, a * dz, a * ((1 - 2*h) * dz**2 + 2*y**-3 - 2*x**-3)


def layer(eps, steps):
    excess = 0.0
    for i in range(steps):
        x = (i + 0.5) / steps
        s = eps * x
        h, dh, ddh = cutoff(x)
        delta = -2 * sin(s / 2)**2
        f = 1 + h * delta
        fp = dh * delta / eps - h * sin(s)
        fpp = ddh * delta / eps**2 - 2 * dh * sin(s) / eps - h * cos(s)
        radial = -fpp / f
        tangent = (1 - fp**2) / f**2
        excess += 3 * (radial - tangent)**2 * f**3
    return 2 * pi**2 * eps * excess / steps


if __name__ == "__main__":
    print("Unit cylinder, length 1, coefficient of |E|^2 = 1")
    print("epsilon     collar     excess     excess/epsilon")
    last = None
    for k in range(2, 10):
        e = 2.0**-k
        value = layer(e, 4096)
        assert abs(value - layer(e, 2048)) < 1e-9
        if last is not None:
            assert 0.48 < value / last < 0.52
        print(f"{e:8.6f}  {6*pi**2:9.5f}  {value:9.5f}  {value/e:12.6f}")
        last = value
