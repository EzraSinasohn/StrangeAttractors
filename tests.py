from strange_attractors_rk4 import *
import numpy as np
from scipy.integrate import solve_ivp
from attractors.langford import langford_func
from attractors.lorenz import lorenz_func
from attractors.rossler import rossler_func
from attractors.thomas import thomas_func
import constants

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
d0 = 1e-8 # separation distance between two trajectories
tau = 1 # time between resets
burn_in = 200

tight_rtol = 1e-9
tight_atol = 1e-12

lorenz_args = (constants.prandtl, constants.rayleigh, constants.geo)
thomas_args = (constants.tb,)
langford_args = (constants.la, constants.lb, constants.lc, constants.ld, constants.le, constants.lf)
rossler_args = (constants.ra, constants.rb, constants.rc)

def run(func, args, start, time):
    # follow the point from "start" for "time" and return where it ends up
    final = scipy.integrate.solve_ivp(func, (0, time), start, method = constants.method, args = args, rtol = tight_rtol, atol = tight_atol)
    return final.y[:, -1]

# follow one trajectory together with a perturbed trajectory, and
# periodically shrink the perturbation back to d0

def benettin(func, args, start, n_steps):
    a = run(func, args, start, burn_in)

    b = a + d0 * np.array([1, 1, 1]) / np.sqrt(3) # random perturbation

    total = 0
    for i in range(n_steps):
        a = run(func, args, a, tau)
        b = run(func, args, b, tau)

        d = np.linalg.norm(b - a)
        total += np.log(d / d0)

        # shrink the perturbation back to d0
        b = a + d0 * (b - a) / d

    return total / (n_steps * tau) # largest lyapunov exponent value