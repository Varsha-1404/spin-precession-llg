# Spin Precession and LLG Damping Simulation

This project simulates a single electron spin moving in a constant magnetic field along the +z axis using the Landau-Lifshitz-Gilbert (LLG) equation in Python. I built it to visualize Larmor precession and how damping pulls a spin to line up with the magnetic field on the Bloch sphere.

## What it does and how it works

- `spin_llg.py` solves the dimensionless LLG equation (`gamma * B = 1`, `b = (0, 0, 1)`) using a simple 4-step Runge-Kutta (RK4) loop and renormalizes the spin vector at each step so its length stays 1. It runs from `t = 0` to `t = 25` (`dt = 0.02`) starting at 70 degrees from the +z axis for three damping values: `alpha = 0.0` (no damping), `0.1` and `0.3`. It saves summary numbers and the `alpha = 0.1` trajectory in `results/` and runs a quick physics check (`check_physics()`).
- `plots.py` saves the 3D Bloch sphere trajectory and spin component time plots in `figures/`.

## How to run

Install numpy and matplotlib:
```bash
pip install -r requirements.txt
```

Run the simulation and make the plots:
```bash
python spin_llg.py
```

## Results

![Bloch Sphere](figures/bloch_sphere.png)

![Spin Components](figures/spin_components.png)

For `alpha = 0.0`, the spin keeps precessing in a flat circle with `mz` staying constant at `0.3420` (drift below `1.7e-10`) and returns to the starting point after one period `t = 2*pi` (error `0.0030`). With damping turned on, the spin spirals up to align with the +z field: at `t = 8`, `mz` reaches `0.8172` for `alpha = 0.1` and `0.9881` for `alpha = 0.3`. By `t = 25`, `mz` reaches `0.9931` (`alpha = 0.1`) and `1.0000` (`alpha = 0.3`). The spin vector length stays equal to 1 within `2.22e-16`.
