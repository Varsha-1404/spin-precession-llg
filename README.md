# Spin Precession and LLG Damping Simulation

This project simulates a single electron spin moving in a constant magnetic field along the +z axis using the Landau-Lifshitz-Gilbert (LLG) equation in Python, and then compares idealized linearized LLG theory against real experimental magnetization precession data from an iron thin film.

## What it does and how it works

- `spin_llg.py` solves the dimensionless LLG equation (`gamma * B = 1`, `b = (0, 0, 1)`) using a simple 4-step Runge-Kutta (RK4) loop and renormalizes the spin vector at each step so its length stays 1. It runs from `t = 0` to `t = 25` (`dt = 0.02`) starting at 70 degrees from the +z axis for `alpha = 0.0`, `0.1` and `0.3`. It saves summary numbers and the `alpha = 0.1` trajectory in `results/` and runs `check_physics()`.
- `plots.py` saves the 3D Bloch sphere trajectory and spin component time plots in `figures/`.
- `compare_experiment.py` loads real TR-MOKE lab measurements on a 20-nm epitaxial Fe(001) film stored in `data/` and compares them against the simplified linearized LLG curve and the full LLG curve after laser heating (`figures/theory_vs_experiment.png`).

## Data source

Real experimental and reference LLG data in `data/` are from Gerevenkov, Shelukhin, Filatov, Dvortsova, and Kalashnikova, *Data repository for Article "Harnessing magnetic anisotropy for nonlinear magnetization precession and spin waves"*, Zenodo, DOI: `10.5281/zenodo.20414743` (CC BY 4.0).

## How to run

Install numpy and matplotlib:
```bash
pip install -r requirements.txt
```

Run the Bloch sphere simulation:
```bash
python spin_llg.py
```

Run the theory vs real lab data comparison:
```bash
python compare_experiment.py
```

## Results

![Bloch Sphere](figures/bloch_sphere.png)

![Spin Components](figures/spin_components.png)

For `alpha = 0.0`, the spin precesses in a flat circle with `mz` staying constant at `0.3420` (drift below `1.7e-10`) and returns after one period `t = 2*pi` (error `0.0030`). With damping turned on, `mz` spirals toward the +z field: at `t = 8`, `mz` reaches `0.8172` (`alpha = 0.1`) and `0.9881` (`alpha = 0.3`), and by `t = 25` reaches `0.9931` and `1.0000`. Spin length stays 1 within `2.22e-16`.

### Theory vs Practical Lab Data

![Theory vs Experiment](figures/theory_vs_experiment.png)

On the real 20-nm Fe(001) TR-MOKE dataset (`1,051` time points; `8` magnetic field points from `10` to `80 mT`), the simple linearized LLG curve before heating misses the nonlinear dip around `30-40 mT` with a mean absolute error (MAE) of **`1.342 GHz`**. The full LLG curve after accounting for heating follows the measured points within **`0.258 GHz`** MAE, about 5 times closer to the real lab measurements.
