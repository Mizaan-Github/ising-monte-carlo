"""Plot results/lieb.json and estimate Tc from the crossings of the Binder cumulant."""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ising_lieb import TC_EXACT

data = {int(L): np.array(rows) for L, rows in json.load(open("results/lieb.json")).items()}
sizes = sorted(data)
fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), constrained_layout=True)
labels = ["Magnetisation  <|M|>", "Binder cumulant  U", "Specific heat per spin"]
for k, (ax, label) in enumerate(zip(axes, labels), start=1):
    for L, c in zip(sizes, ["#86b6ef", "#2a78d6", "#104281"]):
        ax.plot(data[L][:, 0], data[L][:, k], "o-", ms=3, lw=1.4, color=c, label=f"L = {L}")
    ax.axvline(TC_EXACT, color="#666", lw=1, ls="--", label=f"exact Tc = {TC_EXACT:.3f}")
    ax.set(xlabel="Temperature T / J", title=label)
    ax.spines[["top", "right"]].set_visible(False)
axes[0].legend(frameon=False, fontsize=8)
fig.savefig("figures/lieb.png", dpi=170)


def crossing(a, b):
    """Linear fit of U_b - U_a in the critical window, then its zero."""
    T = data[a][:, 0]
    w = abs(T - TC_EXACT) < 0.07
    slope, offset = np.polyfit(T[w], data[b][w, 2] - data[a][w, 2], 1)
    return -offset / slope


for a, b in zip(sizes, sizes[1:]):
    t = crossing(a, b)
    print(f"Binder crossing L = {a}/{b}: Tc = {t:.3f}  ({100 * (t / TC_EXACT - 1):+.1f} % vs exact {TC_EXACT:.4f})")
