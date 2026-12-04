import numpy as np
import scipy
from scipy import *
from attractors.langford import langford_func
from attractors.lorenz import lorenz_func
from attractors.rossler import rossler_func
from attractors.thomas import thomas_func
import constants
import matplotlib.pyplot as plt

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
transient_time = 50

tight_rtol = 1e-10
tight_atol = 1e-13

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
    a = run(func, args, start, transient_time)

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

def euler_lorenz(x0, y0, z0, dt, N):
    prandtl = constants.prandtl
    rayleigh = constants.rayleigh
    geo = constants.geo

    x = x0
    y = y0
    z = z0
    x_list = [x0]
    y_list = [y0]
    z_list = [z0]
    for i in range(N):
        dx = prandtl*(y-x)
        dy = x*(rayleigh-z)-y
        dz = (x*y)-(geo*z)
        x += dx * dt
        y += dy * dt
        z += dz * dt
        x_list.append(x)
        y_list.append(y)
        z_list.append(z)
    return np.array([x_list, y_list, z_list])

def lorenz(x, y, z, method, dt, N, rtol, atol):
    final = scipy.integrate.solve_ivp(lorenz_func, (0, N * dt), (x, y, z), method = method, t_eval = np.linspace(0, N * dt, N), args = lorenz_args, rtol = rtol, atol = atol)
    return final.y

def slopes_for_one_start(point, method, dt, rtol, atol):
    N = int(constants.N * constants.dt / dt)
    if method == 'Euler':
        a = euler_lorenz(point[0], point[1], point[2], dt, N)
        b = euler_lorenz(point[0] + d0, point[1], point[2], dt, N)
    else:
        a = lorenz(point[0], point[1], point[2], method, dt, N, rtol, atol)
        b = lorenz(point[0] + d0, point[1], point[2], method, dt, N, rtol, atol)
    distance = np.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2 + (b[2] - a[2])**2)

    slopes = []
    for _ in range(200): # how many lines drawn to estimate the slope of the linear region
        t1 = np.random.uniform(1, 4) # range of values where the linear region would start (eyeballed using ln(d(t)) vs t plot but subtracting the transient)
        t2 = np.random.uniform(13, 17) # line ends here (also eyeballed)
        ln_d1 = np.log(distance[int(t1 / dt)])
        ln_d2 = np.log(distance[int(t2 / dt)])
        slopes.append((ln_d2 - ln_d1) / (t2 - t1))
    return slopes

transient = scipy.integrate.solve_ivp(lorenz_func, (0, transient_time), (constants.x0, constants.y0, constants.z0), method=constants.method, args=lorenz_args, rtol=constants.rtol, atol=constants.atol)
settled = transient.y[:, -1] # final position after settling

# 10 different points on the attractor
times = [0, 50, 100, 150, 200, 250, 300, 350, 400, 450]
trajectory = scipy.integrate.solve_ivp(lorenz_func, (0, 450), settled, method=constants.method, t_eval=times, args=lorenz_args, rtol=constants.rtol, atol=constants.atol)
starting_points = []
for a in range(len(times)):
    starting_points.append(trajectory.y[:, a])

# I wasn't too sure on how to make the error bars overlap each other for the same method at different tolerances/dt, so I
# asked Claude to make the plotting script (will put acknowledgemet)

runs = [
    (0, 'Euler', constants.dt, None, None, 'tab:blue', 'GUI settings (dt = 0.001, rtol = 1e-9, atol = 1e-12)'),
    (0, 'Euler', constants.dt / 10, None, None, 'tab:orange', '10x tighter (dt / 10 & rtol, atol / 10)'),
    (1, 'RK45', constants.dt, constants.rtol, constants.atol, 'tab:blue', None),
    (1, 'RK45', constants.dt, constants.rtol / 10, constants.atol / 10, 'tab:orange', None),
    (2, 'DOP853', constants.dt, constants.rtol, constants.atol, 'tab:blue', None),
    (2, 'DOP853', constants.dt, constants.rtol / 10, constants.atol / 10, 'tab:orange', None),
]

plt.figure(figsize=(7, 5))
for plot_column, method, dt, rtol, atol, color, label in runs:
    slopes = []
    for point in starting_points:
        slopes += slopes_for_one_start(point, method, dt, rtol, atol)
    mean = np.mean(slopes)
    std = np.std(slopes)
    print(f'{method} dt={dt} rtol={rtol} atol={atol}   mean = {mean}   std = {std}')
    plt.errorbar(plot_column, mean, yerr=std, fmt='o', capsize=8, color=color, alpha=0.7, label=label)

plt.axhline(published_lorenz_lyapunov, linestyle=':', color='red', label=f'Published value ({published_lorenz_lyapunov})')
plt.xticks([0, 1, 2], ['Euler', 'RK45', 'DOP853'])
plt.ylabel('Largest Lyapunov exponent $\\lambda_1$')
plt.title('Largest Lyapunov exponent for the Lorenz attractor across methods & tolerances')
plt.ylim(0.5, 1.3)
plt.legend(loc='upper right')
plt.tight_layout()
plt.savefig('figure1_methods.png', dpi=150)
plt.show()