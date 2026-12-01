def lorenz_func(t, v, prandtl, rayleigh, geo):
    x, y, z = v
    dx = prandtl*(y-x)
    dy = x*(rayleigh-z)-y
    dz = (x*y)-(geo*z)
    return [dx, dy, dz]