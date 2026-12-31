"""Check the laser sintering CFD against the exact thin-film solution and redraw the figures.

Usage: python laser_film.py <output folder>
laser_cfd_points.csv holds the OpenFOAM centreline temperatures, read off the result plots.
"""
import logging
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.special import k0

K, CV, ALPHA = 21.45, 235.0, 8.70e-6          # W/m/K, J/kg/K, m2/s
RHO = K / (ALPHA * CV)                        # kg/m3
D, W, ABSORB, T0 = 1e-6, 30e-6, 0.3, 298.15   # film thickness, 1/e2 radius, absorptivity, K
X0, X1, LX, HY = 150e-6, 250e-6, 400e-6, 150e-6   # scan start, scan end, length, half width
T_MELT, HALF, LATENT = 773.15, 50.0, 105e3    # K, K, J/kg
BLUE, ORANGE, INK, GRID = "#2a78d6", "#eb6834", "#0b0b0b", "#e4e3df"


def film(x, power, speed, n=1500):
    """Exact centreline temperature (K) at the end of the scan, walls included by images."""
    t = (X1 - X0) / speed
    u = (np.arange(n) + 0.5) / n
    s, ds = t * u**2, 2 * t * u / n
    b, xs = W**2 + 8 * ALPHA * s, X1 - speed * s
    gx = sum(np.exp(-2 * (x[:, None] - sg * xs - 2 * i * LX)**2 / b) for i in range(-3, 4) for sg in (1, -1))
    gy = sum(np.exp(-2 * (2 * j * HY)**2 / b) for j in range(-3, 4))
    return T0 + 2 * ABSORB * power / (np.pi * RHO * CV * D) * (gx * gy / b * ds).sum(1)


def rosenthal(x, power, speed):
    """Steady moving line-source temperature (K) on the centreline."""
    xi = x - X1
    r = np.maximum(np.abs(xi), 1e-7)
    return T0 + ABSORB * power / (2 * np.pi * K * D) * k0(speed * r / 2 / ALPHA) * np.exp(-speed * xi / 2 / ALPHA)


def peak_fv(case):
    """Peak temperature (K) from explicit finite volumes; case = (use k(T), latent heat J/kg, cell m)."""
    use_kt, latent, h = case
    speed, power = 0.1, 0.155
    nx, ny = round(LX / h), round(HY / h)
    x, y = (np.arange(nx) + 0.5) * h, (np.arange(ny) + 0.5) * h
    n = int(np.ceil((X1 - X0) / speed / (0.22 * h * h / ALPHA)))
    dt = (X1 - X0) / speed / n
    temp = np.full((nx, ny), T0)
    source = 2 * ABSORB * power / (np.pi * W**2 * D) * np.exp(-2 * y**2 / W**2)

    def cv(t):
        """Specific heat with the latent heat spread over the melting window."""
        return CV + latent / HALF * np.clip(1 - np.abs(t - T_MELT) / HALF, 0, None)

    for m in range(n):
        rate = np.exp(-2 * (x - X0 - speed * (m + 0.5) * dt)**2 / W**2)[:, None] * source
        k = 22.43 - 0.003775 * temp if use_kt else np.full_like(temp, K)
        fx = 0.5 * (k[1:] + k[:-1]) * np.diff(temp, axis=0) / h**2
        fy = 0.5 * (k[:, 1:] + k[:, :-1]) * np.diff(temp, axis=1) / h**2
        rate[:-1] += fx
        rate[1:] -= fx
        rate[:, :-1] += fy
        rate[:, 1:] -= fy
        heat = rate * dt / RHO
        temp = temp + heat / cv(temp + 0.5 * heat / cv(temp))
    return temp.max()


def style(ax, title):
    """Apply the shared axis style."""
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold", color=INK)
    ax.set_xlabel("x (µm)")
    ax.grid(color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)


def main(out):
    """Compare every case, separate the two property effects and write the figures."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    plt.rcParams.update({"font.size": 10, "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]})
    pts = np.genfromtxt(Path(__file__).with_name("laser_cfd_points.csv"), delimiter=",", names=True)
    x = np.linspace(0, LX, 801)

    def cfd(speed, power):
        """Return the CFD points of one case."""
        return pts[(pts["v_m_per_s"] == speed) & (pts["P_W"] == power)]

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.7), sharey=True, layout="constrained")
    for ax, speed in zip(axes, (0.1, 0.5, 1.0)):
        c = cfd(speed, 0.055)
        ax.plot(x * 1e6, rosenthal(x, 0.055, speed), "--", color=ORANGE, lw=1.8, label="Rosenthal (steady, point source)")
        ax.plot(x * 1e6, film(x, 0.055, speed), color=INK, lw=1.6, label="Exact film solution")
        ax.plot(c["x_um"][::3], c["T_K"][::3], "o", ms=5, color=BLUE, mec="white", mew=0.7, label="OpenFOAM")
        style(ax, f"{speed * 1000:.0f} mm/s")
        ax.set_ylim(280, 720)
    axes[0].set_ylabel("centreline temperature (K)")
    fig.legend(*axes[0].get_legend_handles_labels(), frameon=False, fontsize=10, ncol=3, loc="outside lower center")
    fig.savefig(out / "speed.png", dpi=170)

    fig, ax = plt.subplots(figsize=(7.4, 4.2), layout="constrained")
    for power in (0.027, 0.08, 0.155):
        c = cfd(0.1, power)
        t = film(x, power, 0.1)
        ax.plot(x * 1e6, t, color=INK, lw=1.6, label="Exact film solution" if power == 0.027 else None)
        ax.plot(c["x_um"][::3], c["T_K"][::3], "o", ms=5, color=BLUE, mec="white", mew=0.7, label="OpenFOAM" if power == 0.027 else None)
        ax.annotate(f"{power * 1000:.0f} mW", (x[t.argmax()] * 1e6, t.max()), (0, 7), textcoords="offset points", ha="center", color=INK)
    ax.axhline(573.15, color="#8a8984", lw=1.2, ls=":")
    ax.text(2, 580, "assumed sintering threshold, 573 K", color="#52514e", fontsize=9)
    ax.set_ylabel("centreline temperature (K)")
    ax.set_ylim(280, 1090)
    style(ax, "100 mm/s, three laser powers")
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    fig.savefig(out / "power.png", dpi=170)

    for speed, power in ((0.1, 0.055), (0.5, 0.055), (1.0, 0.055), (0.1, 0.027), (0.1, 0.08), (0.1, 0.155)):
        c = cfd(speed, power)
        e = c["T_K"] - np.interp(c["x_um"] * 1e-6, x, film(x, power, speed))
        logging.info("v %.1f P %.3f: exact peak %.1f K, curve rms %.1f K, max %.1f K", speed, power, film(x, power, speed).max(), np.sqrt(np.mean(e**2)), np.abs(e).max())
    cases = [(False, 0.0, 4e-6), (True, 0.0, 4e-6), (False, LATENT, 4e-6), (True, LATENT, 4e-6), (False, 0.0, 2e-6), (True, LATENT, 2e-6)]
    with ProcessPoolExecutor(4) as pool:
        for case, peak in zip(cases, pool.map(peak_fv, cases)):
            logging.info("k(T) %s, latent %.0f J/kg, cell %.0f µm: peak %.1f K", case[0], case[1], case[2] * 1e6, peak)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
