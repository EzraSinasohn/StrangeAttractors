def rossler_func(t, v, a, b, c):
    x, y, z = v
    dx = -y - z
    dy = x + a * y
    dz = b + z * (x - c)
    return [dx, dy, dz]