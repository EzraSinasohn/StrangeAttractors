from strange_attractors_rk4 import *

"""
tests.py

The following tests were run, as asked by GSI Dingyi:
1. Comparison of the largest Lyapunov exponent using the slope of the linear regime of the
ln(d(t)) vs t plot, compared to the standard method (Benettin method)
2. Proof that the largest Lyapunov exponent is not source dependent
3. Comparison of the largest Lyapunov exponents of all attractors
(Lorenz, Thomsa, Langford, Rossler) to published literature values
"""

published_lorenz_lyapunov = 0.9056

def benettin():
    x0 = constants.x0
    y0 = constants.y0
    z0 = constants.z0