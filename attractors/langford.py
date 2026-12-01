def langford_func(t, v, a, b, c, d, e, f):
    x, y, z = v
    dx = (z - b) * x - d * y
    dy = d * x + (z - b) * y
    dz = c + a * z - ((z ** 3) / 3) - ((x ** 2) + (y ** 2)) * (1 + e * z) + f * z * (x ** 3)
    return [dx, dy, dz]