"""Check the sampler against the full enumeration of the 2 x 2 cell system (12 spins, 4096 states)."""
from itertools import product

import numpy as np

from ising_lieb import Lieb, run

model = Lieb(2, np.random.default_rng(0))
E, M = [], []
for s in product((-1, 1), repeat=12):
    model.v, model.h, model.u = np.array(s, dtype=np.int8).reshape(3, 2, 2)
    E.append(model.energy()); M.append(abs(model.magnetisation()))
E, M = np.array(E), np.array(M)
for T in (1.0, 1.5, 2.5):
    p = np.exp(-(E - E.min()) / T); p /= p.sum()
    c = (p @ E ** 2 - (p @ E) ** 2) / (12 * T ** 2)
    _, m_mc, _, c_mc = run(2, [T], 1000, 60000, seed=1)[0]
    print(f"T = {T}: <|M|> exact {p @ M:.4f}, sampled {m_mc:.4f} | C exact {c:.4f}, sampled {c_mc:.4f}")
    assert abs(p @ M - m_mc) < 0.015 and abs(c - c_mc) < 0.03
