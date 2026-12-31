"""Draw the stenosis project figures. Usage: python stenosis_figures.py NPZ_DIR OUT_DIR"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.tri import Triangulation

S, OUT = sys.argv[1:3]
C = {"A": "#2a78d6", "B": "#eb6834"}
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e1e0d9"
SEQ = LinearSegmentedColormap.from_list("blue", ["#f4f9ff", "#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])
LABEL = {"A": "Case A (10 mm throat)", "B": "Case B (6 mm throat)"}
plt.rcParams.update({"font.family": "Arial", "font.size": 10, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": .8})
D = {n: np.load(f"{S}/{n}.npz") for n in "AB"}


def section(d, edges):
    """Return bin centres, mean wall shear and mean static pressure along the flow direction (mm)."""
    x, xw = -d["cc"][:, 2] * 1e3, -d["wz"] * 1e3
    tau = d["raw"] / d["area"]
    i, j = np.digitize(x, edges), np.digitize(xw, edges)
    k = range(1, len(edges))
    tw = np.array([np.average(tau[j == b], weights=d["area"][j == b]) for b in k])
    return (edges[1:] + edges[:-1]) / 2, tw, np.array([d["P"][i == b].mean() for b in k])


def velocity():
    """Draw axial velocity on the vessel mid-plane for both cases."""
    f, ax = plt.subplots(2, 1, figsize=(8, 4.9), sharex=True, layout="constrained")
    for a, n in zip(ax, "AB"):
        d = D[n]; s = np.abs(d["cc"][:, 0]) < 3.5e-4
        x, y, u = -d["cc"][s, 2] * 1e3, d["cc"][s, 1] * 1e3, -d["U"][s, 2]
        o = np.argsort(-d["wz"]); xs = np.linspace(-50, 50, 201); rad = np.interp(xs, -d["wz"][o] * 1e3, d["wr"][o] * 1e3)
        t = Triangulation(x, y); cx, cy = x[t.triangles].mean(1), y[t.triangles].mean(1)
        t.set_mask(np.abs(cy) > np.interp(cx, xs, rad))
        m = a.tripcolor(t, np.maximum(u, 0), cmap=SEQ, shading="gouraud", vmin=0, rasterized=True)
        a.tricontour(t, u, levels=[0], colors=C["B"], linewidths=1.4)
        a.plot(xs, rad, color=INK, lw=1.2); a.plot(xs, -rad, color=INK, lw=1.2)
        a.set(aspect="equal", ylabel="y (mm)", ylim=(-11.5, 11.5), xlim=(-51, 51)); a.grid(False)
        a.set_title(LABEL[n], loc="left", fontsize=10.5, color=INK, weight="bold")
        f.colorbar(m, ax=a, shrink=.85, pad=.015).set_label("axial velocity (m/s)")
    ax[1].set_xlabel("distance along the vessel from the throat (mm), flow left to right")
    f.savefig(f"{OUT}/velocity.png", dpi=180); plt.close(f)


def profiles():
    """Draw wall shear stress and pressure along the vessel for both cases."""
    f, ax = plt.subplots(1, 2, figsize=(8.4, 3.4), layout="constrained")
    e = np.linspace(-50, 50, 81)
    for n in "AB":
        x, t, p = section(D[n], e)
        ax[0].plot(x, t, color=C[n], lw=2, label=LABEL[n]); ax[1].plot(x, p - 13332, color=C[n], lw=2, label=LABEL[n])
    ax[0].set(ylabel="wall shear stress (Pa)", xlabel="distance from the throat (mm)", ylim=(0, None))
    ax[1].set(ylabel="static pressure relative to outlet (Pa)", xlabel="distance from the throat (mm)")
    ax[0].legend(frameon=False, loc="upper right", fontsize=9)
    f.savefig(f"{OUT}/profiles.png", dpi=180); plt.close(f)


def inlet():
    """Draw the inlet waveform that was run and the pulse with the time offset added."""
    t = np.linspace(0, 1, 2001); on = (t <= .218) | ((t > .5) & (t <= .718))
    f, a = plt.subplots(figsize=(7.4, 2.9), layout="constrained")
    a.plot(t, np.where(on, .5 * np.sin(4 * np.pi * (t + .0160226)), .1), color=MUTED, lw=1.6, ls=(0, (5, 3)), label="t + 0.0160226 (likely intent)")
    a.plot(t, np.where(on, .5 * np.sin(4 * np.pi * t * .0160226), .1), color=C["A"], lw=2, label="t × 0.0160226 (as run)")
    a.set(xlabel="time (s)", ylabel="inlet velocity (m/s)", xlim=(0, 1), ylim=(0, .55)); a.legend(frameon=False, fontsize=9, loc="upper right", bbox_to_anchor=(1, 1.02))
    f.savefig(f"{OUT}/inlet.png", dpi=180); plt.close(f)


for g in (velocity, profiles, inlet):
    g()
