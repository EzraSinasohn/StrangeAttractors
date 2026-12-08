from tests import *
import matplotlib.pyplot as plt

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
plt.savefig('tests/figures/figure1_methods.png', dpi=150)
plt.show()