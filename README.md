![Illustration: domains of up and down spins in an Ising model](assets/banner.jpg)

# Ising model by Monte Carlo

**Course project, third year of the Bachelor in Physics.**
Mizaan Katchera · CY Cergy Paris Université · March 2023
Teachers: Andréas Honecker, Mohammed Alkhateeb, Burak Civitcioglu

[Report (PDF)](report/report.pdf) · [Code](ising_metropolis.py)

A ferromagnetic Ising model simulated with the Metropolis algorithm. The project started from the Lieb lattice, a square lattice with a quarter of its sites removed.

## What it does

* Simulates three lattice sizes (L = 22, 50, 70) at 24 temperatures.
* Runs 1,000 sweeps to reach equilibrium, then 10,000 sweeps of measurements at each temperature.
* Plots the magnetisation, the Binder cumulant and the specific heat against temperature.

## Known issue

The report finds a critical temperature near 2.25, close to the square lattice (2.269). The Lieb lattice should give about 1.308. The cause is in `sweep`: half of the sites only see their diagonal neighbours, so they behave like an ordinary square lattice. The code is left as submitted.

## Run it

```bash
pip install numpy matplotlib
python ising_metropolis.py
```

It is written in plain Python loops, so a full run is slow. Use smaller `Sizes` for a quick test.

Translated from French in 2026. The work itself is unchanged.
