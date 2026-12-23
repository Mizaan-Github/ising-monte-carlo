# Ising model by Monte Carlo

**Course project, third year of the Bachelor in Physics.**
Mizaan Katchera · CY Cergy Paris Université · March 2023
Teachers: Andréas Honecker, Mohammed Alkhateeb, Burak Civitcioglu

[Report (PDF, English)](report/report.pdf) · [Code](ising_metropolis.py) · [Original files (French)](original-fr)

A ferromagnetic Ising model simulated with the Metropolis algorithm. The project started from the Lieb lattice, a square lattice with a quarter of its sites removed.

## What it does

* Simulates three lattice sizes (L = 22, 50, 70) at 24 temperatures.
* Runs 1,000 sweeps to reach equilibrium, then 10,000 sweeps of measurements at each temperature.
* Plots the magnetisation, the Binder cumulant and the specific heat against temperature.

## Run it

```bash
pip install numpy matplotlib
python ising_metropolis.py
```

It is written in plain Python loops, so a full run is slow. Use smaller `Sizes` for a quick test.

The original French files are in [`original-fr/`](original-fr). The text and the code comments were translated in 2026 and the work itself is unchanged.
