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

## Correction (2026)

The report finds a critical temperature near 2.25, the value of the ordinary square lattice (2.269). For the Lieb lattice, the exact value is 1.308. The original code made half of the sites see only their diagonal neighbours, so they behaved like a square lattice.

[`lieb/`](lieb) is a new simulation with the right neighbours. The transition now appears where it should: the Binder cumulants cross at 1.29, within 2% of the exact value.

![Magnetisation, Binder cumulant and specific heat of the corrected simulation. The transition is at the exact critical temperature](assets/lieb.png)

The sampler was also checked against the exact answer on a small lattice of 12 spins. The original report and code are left as submitted.

## Run it

```bash
pip install numpy matplotlib
python ising_metropolis.py        # original project
cd lieb && python critical.py     # corrected simulation, about 2 minutes
```

It is written in plain Python loops, so a full run is slow. Use smaller `Sizes` for a quick test.

Translated from French in 2026. The work itself is unchanged.
