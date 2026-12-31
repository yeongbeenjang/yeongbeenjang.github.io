"""Draw the W/Cu thermal expansion figures. Usage: python wcu_figures.py <output folder>

Room-temperature properties are from Wang et al., Sci. Rep. 10 (2020) 1359, Table 1.
The 450 °C stress-free temperature follows Li and You, Fusion Eng. Des. 101 (2015) 1-8.
"""
import logging
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle, Wedge

A_W, A_CU, T_ROOM = 4.5e-6, 16.7e-6, 20.0      # 1/K, 1/K, °C
YIELD, E_CU = 69e6, 125e9                      # Pa, oxygen-free copper
T_NOW, T_SINTER, T_AGE = 450.0, 280.0, 475.0   # °C
GREY, COPPER, INK, MUTED, GRID, RED = "#b9bcc2", "#e2a06f", "#0b0b0b", "#52514e", "#e1e0d9", "#c2312b"
plt.rcParams.update({"font.family": "Malgun Gothic", "font.size": 10, "axes.unicode_minus": False, "axes.edgecolor": MUTED,
                     "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False})


def mismatch(t_ref):
    """Fully constrained W/Cu mismatch strain (%) after cooling from t_ref (°C) to room temperature."""
    return (A_CU - A_W) * (np.asarray(t_ref) - T_ROOM) * 100


def strain(path):
    """Plot mismatch strain against the stress-free temperature and save it to path."""
    f, ax = plt.subplots(figsize=(7.6, 4.1), layout="constrained")
    t = np.array([T_ROOM, 660]); limit = YIELD / E_CU * 100
    ax.axvspan(T_AGE, 680, color="#f3e3e1", lw=0)
    ax.text(T_AGE + 6, .04 + limit, "CuCrZr 시효 온도 475 °C 초과:\n냉각관이 물러지는 구간", color=RED, fontsize=9, va="bottom")
    ax.plot(t, mismatch(t), color=INK, lw=2)
    ax.axhline(limit, color=MUTED, lw=1.2, ls="--")
    ax.text(676, limit - .012, f"무산소동의 탄성 한계 {limit:.3f} %", color=MUTED, fontsize=9, ha="right", va="top")
    for tr, label in ((T_NOW, "현재 공정의 기준 온도 450 °C"), (T_SINTER, "제안한 구리 소결 280 °C")):
        e = float(mismatch(tr))
        ax.plot([tr, tr], [0, e], color=GRID, lw=1.2, zorder=0)
        ax.plot(tr, e, "o", ms=9, color=RED if tr == T_SINTER else INK, mec="white", mew=1.5, zorder=4)
        ax.text(tr - 12, e + .012, f"{label}\n{e:.2f} %", ha="right", va="bottom", color=INK)
        logging.info("T_ref %.0f °C: mismatch %.4f %%, %.1f x elastic limit, plastic part %.3f %%", tr, e, e / limit, e - limit)
    ax.set(xlabel="응력이 없다고 보는 기준 온도 (°C)", ylabel="열팽창 불일치 변형률 (%)", xlim=(0, 680), ylim=(0, .8))
    ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True)
    f.savefig(path, dpi=200); plt.close(f)


def constraint(path):
    """Sketch free contraction, a bending strip and the constrained monoblock (not to scale) and save it to path."""
    f, axs = plt.subplots(1, 3, figsize=(9.6, 3.3), layout="constrained")
    a = axs[0]
    a.add_patch(Rectangle((0, 1.45), 9.4, 1.1, fc=GREY, ec=INK)); a.add_patch(Rectangle((0, 0), 7.8, 1.1, fc=COPPER, ec=INK))
    a.plot([10, 10], [-.5, 3.0], color=MUTED, ls="--", lw=1); a.text(10, 3.15, "식기 전 길이", ha="center", color=MUTED, fontsize=9)
    a.text(4.6, 2.0, "텅스텐", ha="center", va="center"); a.text(3.9, .55, "구리", ha="center", va="center")
    a.annotate("", (10, .55), (7.8, .55), arrowprops=dict(arrowstyle="<->", color=RED)); a.text(8.9, -.1, "약 3.7배", color=RED, ha="center", va="top", fontsize=9)
    a.set(xlim=(-.5, 11.5), ylim=(-3, 5.4), title="붙이지 않으면 따로 줄어든다")
    b = axs[1]
    for r, c in ((9.0, GREY), (7.9, COPPER)): b.add_patch(Wedge((0, 0), r, 58, 122, width=1.1, fc=c, ec=INK))
    b.text(0, 8.45, "텅스텐", ha="center", va="center"); b.text(0, 7.35, "구리", ha="center", va="center")
    b.set(xlim=(-6, 6), ylim=(3.6, 12), title="얇은 띠는 휘면서 응력을 던다")
    c = axs[2]
    c.add_patch(Rectangle((-3.5, -3.5), 7, 7, fc=GREY, ec=INK)); c.add_patch(Circle((0, 0), 2.1, fc=COPPER, ec=RED, lw=2))
    c.add_patch(Circle((0, 0), 1.3, fc="#dcebf7", ec=INK)); c.text(0, 0, "냉각수", ha="center", va="center", fontsize=9)
    c.text(0, 2.75, "텅스텐", ha="center", va="center")
    for q in np.radians([0, 90, 180, 270]) + np.pi / 4:
        c.annotate("", (1.45 * np.cos(q), 1.45 * np.sin(q)), (2.1 * np.cos(q), 2.1 * np.sin(q)), arrowprops=dict(arrowstyle="->", color=RED, lw=1.6))
    c.set(xlim=(-4.6, 4.6), ylim=(-3.9, 3.9), title="모노블록은 휠 수 없다")
    for x in axs: x.set_aspect("equal"); x.axis("off"); x.title.set_fontsize(11)
    f.savefig(path, dpi=200); plt.close(f)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    strain(f"{sys.argv[1]}/strain.png"); constraint(f"{sys.argv[1]}/constraint.png")
