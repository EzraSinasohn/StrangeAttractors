"""
constants.py

This file contains the constants used in the simulation such that it is
easy for graders to change them when testing the project.

In the main file: import constants.py

Such that self.x0 = constants.x0 

"""

# Initial conditions for the simulation
x0 = 0.1
y0 = 0
z0 = 0
N = 100000
dt = 0.001
transient_time = 50

# Attractor parameters
# Order: prandtl, rayleigh, geo | tb | la, lb, lc, ld, le, lf | ra, rb, rc
defaults = [10, 28, 8/3, 0.195, 0.95, 0.7, 0.6, 3.5, 0.25, 0.1, 0.2, 0.2, 5.7]

# Lorenz
prandtl = defaults[0]
rayleigh = defaults[1]
geo = defaults[2]

# Thomas
tb = defaults[3]

# Langford
la = defaults[4]
lb = defaults[5]
lc = defaults[6]
ld = defaults[7]
le = defaults[8]
lf = defaults[9]

# Rossler
ra = defaults[10]
rb = defaults[11]
rc = defaults[12]

# Sliders: These are used because Qslider only accepts integers, so real
# values must be scaled up to integers
scale = 1000000
prandtl_box_range = (0, 30000000)
rayleigh_box_range = (0, 50000000)
geo_box_range = (0, 5000000)

tb_box_range = (0, 1000000)

la_box_range = (0, 2000000)
lb_box_range = (0, 1000000)
lc_box_range = (0, 1000000)
ld_box_range = (0, 5000000)
le_box_range = (0, 1000000)
lf_box_range = (0, 1000000)

ra_box_range = (0, 1000000)
rb_box_range = (0, 1000000)
rc_box_range = (0, 10000000)

# Solver parameters (used in scipy.integrate.solve_ivp)
method = 'DOP853'
rtol = 1e-9
atol = 1e-12