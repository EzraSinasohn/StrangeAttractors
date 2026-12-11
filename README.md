# Strange Attractors
## Authors

Inigo Concepcion, Felina Kay, Yijun Lin, Bryanna Nguyen, Ezra Sinasohn, and Trevor Huang.

## Project Overview

Strange attractors are attractors with fractal structures that usually arise from dissipative chaotic systems. Paradoxically, these systems are both deterministic and unpredictable. Trajectories are bounded within the same region and evolve based on the known the known differential equations for the attractor, but trajectories near another on the attractor experience extreme sensitivity to initial conditions and diverge exponentially.

This project aims to make strange attractors more intuitive for students trying to learn through a GUI with adjustable conditions to watch the attractor change in real time.

## How to launch the application

The interactive GUI can be launched with `python strange_attractors.py` in the root directory of this project.

## How to use the GUI

1. Select an attractor (**Lorenz**, **Thomas**, **Langford**, or **Rössler**).
2. The `x`, `y`, and `z` values can be changed to see how the starting point affects the trajectory.
3. Adjust the attractor-specific parameter sliders to visualize change.
4. `N` and `dt` can also be changed to alter the sampling frequency and length of the simulation.
5. The **Reset** button can be used to return the coordinate values to their defaults.
6. The **Table** button open a table of the coordinate points at the set times that they were sampled at in the simulation (not the time step for the integration solver).
7. Use **New Window** to open a second window for the same attractor.
8. In the second window, change the parameters or initial conditions, then select **Compare Values** to compare it with the original trajectory.

The comparison view plots the growth of separation distance between the two trajectories on a logarithmic scale as the simulation runs. The sliders can be used to estimate a Lyapunov exponent over a selected time range, with the slope of the linear region approximating the largest Lyapunov exponent between the pair of trajectories. 

## Repository Structure

- `strange_attractors.py` launches the PyQt application and builds the GUI.
- `constants.py` contains values used in the simulation for graders to easily access while testing the project.
- `attractors/` contains the differential equations for the Lorenz, Thomas, Langford, and Rössler attractors.
- `tests/` contains the tests used to generate the Lyapunov exponents presented in the paper and the scripts that generated the plots.
- `tests/figures/` contains the figures generated for calculated largest Lyapunov exponents across methods and tolerances.
- `checkpoint/` is a snapshot of the project during the project checkpoint.
- `requirements.txt` contains the Python dependencies necessary to run this project.

## Acknowledgements

Claude was used to assist in the plotting scripts for the figures in `benettin_method_plot.py` and `slope_method_plot.py` but all code used to curate the data in `tests.py` was done by our group.