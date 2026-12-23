"""Longer runs close to the transition, and Tc from the crossings of the Binder cumulant."""
from multiprocessing import Pool

import numpy as np

from ising_lieb import TC_EXACT, run

TEMPERATURES = np.round(np.linspace(1.26, 1.36, 9), 4)
SIZES = (8, 16, 32)


def job(L):
    return run(L, TEMPERATURES, 5000, 60000, seed=100 + L)[:, 2]


if __name__ == "__main__":
    with Pool(3) as pool:
        U = dict(zip(SIZES, pool.map(job, SIZES)))
    for a, b in zip(SIZES, SIZES[1:]):
        slope, offset = np.polyfit(TEMPERATURES, U[b] - U[a], 1)
        tc = -offset / slope
        print(f"L = {a}/{b}: Tc = {tc:.3f} ({100 * (tc / TC_EXACT - 1):+.1f} % vs exact {TC_EXACT:.3f})")
