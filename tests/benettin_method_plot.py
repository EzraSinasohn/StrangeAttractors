from tests import *
import matplotlib.pyplot as plt

# Code adapted from slope_method_plot.py
runs = [
    (0, 'Euler', constants.dt, None, None, 'tab:blue', 'GUI settings (dt = 0.001, rtol = 1e-9, atol = 1e-12)'),
    (0, 'Euler', constants.dt / 10, None, None, 'tab:orange', '10x tighter (dt / 10 & rtol, atol / 10)'),
    (1, 'RK45', constants.dt, constants.rtol, constants.atol, 'tab:blue', None),
    (1, 'RK45', constants.dt, constants.rtol / 10, constants.atol / 10, 'tab:orange', None),
    (2, 'DOP853', constants.dt, constants.rtol, constants.atol, 'tab:blue', None),
    (2, 'DOP853', constants.dt, constants.rtol / 10, constants.atol / 10, 'tab:orange', None),
]

plt.figure(figsize=(8, 5))
for plot_column, method, dt, rtol, atol, color, label in runs:
    slopes = []
    for point in starting_points:
        slopes += slopes_for_one_start(point, method, dt, rtol, atol)
    mean = np.mean(slopes)
    std = np.std(slopes)
    print(f'{method} dt={dt} rtol={rtol} atol={atol}   mean = {mean}   std = {std}')
    plt.errorbar(plot_column, mean, yerr=std, fmt='o', capsize=8, color=color, alpha=0.7, label=label)

# now to add the benettin method for comparison
benettin_values = []
for point in starting_points:
    benettin_values.append(benettin(lorenz_func, lorenz_args, point, 1000))
mean = np.mean(benettin_values)
std = np.std(benettin_values)
print(f'Benettin DOP853  rtol={tight_rtol} atol={tight_atol}   mean = {mean:.4f}   std = {std:.4f}')
plt.errorbar(3, mean, yerr=std, fmt='s', capsize=8, color='black', label=f'Benettin (rtol={tight_rtol:g}, atol={tight_atol:g})')

plt.axhline(published_lorenz_lyapunov, linestyle=':', color='red', label=f'published value ({published_lorenz_lyapunov})')
plt.xticks([0, 1, 2, 3], ['Euler', 'RK45', 'DOP853', 'Benettin (DOP853)'])
plt.ylabel('largest Lyapunov exponent $\\lambda_1$')
plt.title('Slope method vs Benettin method for the Lorenz attractor')
plt.ylim(0.5, 1.3)
plt.legend(loc='upper right', fontsize=9)
plt.tight_layout()
plt.savefig('tests/figures/figure2_benettin.png', dpi=150)
plt.show()