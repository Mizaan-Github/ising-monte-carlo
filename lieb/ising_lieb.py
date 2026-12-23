"""Metropolis Monte Carlo for the ferromagnetic Ising model on the Lieb lattice.

The Lieb lattice is a square lattice of L x L cells with one spin on each vertex (4 neighbours)
and one on the middle of each edge (2 neighbours): 3 L^2 spins, J = k_B = 1.
Vertices only touch edges, so each group is updated at once.
"""
import argparse
import json
import time

import numpy as np

TC_EXACT = 2 / np.log(1 + np.sqrt(2) + np.sqrt(2 + 2 * np.sqrt(2)))  # decorated square lattice


class Lieb:
    def __init__(self, L, rng):
        self.L, self.rng, self.N = L, rng, 3 * L * L
        self.v, self.h, self.u = (np.ones((L, L), dtype=np.int8) for _ in range(3))

    def _flip(self, s, field, T):
        dE = 2 * s * field
        s[self.rng.random(s.shape) < np.exp(-dE / T)] *= -1

    def sweep(self, T):
        v, h, u = self.v, self.h, self.u
        self._flip(v, h + np.roll(h, 1, 1) + u + np.roll(u, 1, 0), T)
        self._flip(h, v + np.roll(v, -1, 1), T)
        self._flip(u, v + np.roll(v, -1, 0), T)

    def energy(self):
        v = self.v.astype(int)
        return -int((self.h * (v + np.roll(v, -1, 1)) + self.u * (v + np.roll(v, -1, 0))).sum())

    def magnetisation(self):
        return (int(self.v.sum()) + int(self.h.sum()) + int(self.u.sum())) / self.N


def run(L, temperatures, thermal, measure, seed):
    """Heat from the ordered state; return |M|, Binder cumulant and specific heat per spin."""
    model, out = Lieb(L, np.random.default_rng(seed)), []
    for T in temperatures:
        for _ in range(thermal):
            model.sweep(T)
        m, e = np.empty(measure), np.empty(measure)
        for k in range(measure):
            model.sweep(T)
            m[k], e[k] = model.magnetisation(), model.energy()
        m2, m4 = (m ** 2).mean(), (m ** 4).mean()
        out.append([T, abs(m).mean(), 1 - m4 / (3 * m2 ** 2), e.var() / (T ** 2 * model.N)])
    return np.array(out)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--sizes", type=int, nargs="+", default=[8, 16, 32])
    a.add_argument("--thermal", type=int, default=3000)
    a.add_argument("--measure", type=int, default=30000)
    a.add_argument("--out", default="results/lieb.json")
    a = a.parse_args()
    Ts = np.unique(np.round(np.r_[np.linspace(.6, 1.2, 7), np.linspace(1.22, 1.42, 11), np.linspace(1.5, 2.4, 7)], 3))
    res = {}
    for L in a.sizes:
        t = time.time()
        res[L] = run(L, Ts, a.thermal, a.measure, seed=L).tolist()
        print(f"L = {L}: {time.time() - t:.0f} s", flush=True)
    json.dump(res, open(a.out, "w"))
