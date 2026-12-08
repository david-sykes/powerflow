"""Draw a simple real three-phase system above its one-phase model, with each quantity marked.

Used in notes/03_balanced_three_phase.md section 4.
Run: uv run python notes/diagrams/real_to_model.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

out = Path(__file__).with_suffix(".svg")

COL = {"a": "#dc2626", "b": "#ca8a04", "c": "#2563eb"}
INK, MUTED, NOTE, NEUT = "#1d1d1b", "#6b6a64", "#9333ea", "#6b6a64"

fig, ax = plt.subplots(figsize=(13, 8.4))

XB1, XB2 = 3.0, 8.6          # bus positions, the same in both diagrams
ZX0, ZX1 = 5.0, 6.4          # impedance box
XEND = 10.6                  # where the wires meet the load


def zbox(y, col=INK):
    ax.add_patch(Rectangle((ZX0, y - 0.13), ZX1 - ZX0, 0.26, facecolor="white", edgecolor=col, lw=1.8, zorder=3))


def arrow(x0, y0, x1, y1, col, both=False, lw=1.5):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="<->" if both else "-|>", color=col, lw=lw, mutation_scale=14))


def bus_marker(x, y0, y1, label):
    ax.add_patch(FancyBboxPatch((x - 0.12, y0), 0.24, y1 - y0, boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor="none", edgecolor=INK, lw=1.2, ls="--", zorder=4))
    ax.text(x, y1 + 0.12, label, ha="center", va="bottom", fontsize=9.5)


# ================================================================ top: real system
Y = {"a": 7.2, "b": 6.6, "c": 6.0}
YN = 5.2

ax.text(0.1, 8.15, "Real system: three phase wires and a neutral", fontsize=13, weight="bold")

# Source
ax.add_patch(FancyBboxPatch((0.3, YN - 0.1), 1.2, Y["a"] - YN + 0.2, boxstyle="round,pad=0.02,rounding_size=0.1",
                            facecolor="white", edgecolor=INK, lw=1.6, zorder=3))
ax.text(0.9, (Y["a"] + YN) / 2, "three-\nphase\nsource\n\n11 kV", ha="center", va="center", fontsize=9.5, zorder=4)
ax.text(0.9, YN - 0.25, "quoted line-to-line:\n$V_{LL}$ = 11 kV,\n$V_{LN}$ = 6.35 kV", ha="center", va="top", fontsize=8.5, color=MUTED)

# Wires and impedance boxes
for p, y in Y.items():
    ax.plot([1.5, XEND], [y, y], color=COL[p], lw=2.4, zorder=1)
    zbox(y, COL[p])
    ax.text(XEND + 1.45, y, p, color=COL[p], ha="left", va="center", fontsize=12, weight="bold")
ax.plot([1.5, XEND], [YN, YN], color=NEUT, lw=1.8, ls="--", zorder=1)
ax.text(XEND + 1.45, YN, "N", color=NEUT, ha="left", va="center", fontsize=12, weight="bold")
ax.text((ZX0 + ZX1) / 2, Y["a"] + 0.25, "z = R + jX in each wire", ha="center", va="bottom", fontsize=9.5, color=NOTE)
ax.text((ZX0 + ZX1) / 2, YN + 0.15, "neutral: 0 V, and no current\nwhen the phases are balanced",
        ha="center", va="bottom", fontsize=8.5, color=MUTED)

# Line currents
for p, y in Y.items():
    arrow(3.7, y + 0.12, 4.4, y + 0.12, COL[p], lw=1.8)
    ax.text(4.5, y + 0.12, f"$I_{p}$", color=COL[p], va="center", fontsize=11)

# Buses
bus_marker(XB1, YN - 0.15, Y["a"] + 0.15, "bus 1")
bus_marker(XB2, YN - 0.15, Y["a"] + 0.15, "bus 2")

# Voltage definitions
arrow(XB1 - 0.45, Y["a"], XB1 - 0.45, Y["b"], NOTE, both=True)
ax.text(XB1 - 0.55, (Y["a"] + Y["b"]) / 2, "$V_{LL}$\n11 kV", ha="right", va="center", fontsize=10, color=NOTE)
arrow(XB2 + 0.45, Y["a"], XB2 + 0.45, YN, NOTE, both=True)
ax.text(XB2 + 0.55, (Y["a"] + YN) / 2 + 0.25, "$V_{LN}$", ha="left", va="center", fontsize=10, color=NOTE)

# Load
ax.add_patch(FancyBboxPatch((XEND, YN - 0.1), 0.95, Y["a"] - YN + 0.2, boxstyle="round,pad=0.02,rounding_size=0.1",
                            facecolor="white", edgecolor=INK, lw=1.6, zorder=3))
ax.text(XEND + 0.475, (Y["a"] + YN) / 2, "load\n$P_{3\\phi}$\n$Q_{3\\phi}$", ha="center", va="center", fontsize=9.5, zorder=4)
ax.text(XEND + 0.475, YN - 0.25, "star, delta\nor both", ha="center", va="top", fontsize=8.5, color=MUTED)

# ================================================================ bottom: model
YW = 2.4
YR = 0.6
ax.text(0.1, 3.55, "Model: one phase (phase a)", fontsize=13, weight="bold")

ax.plot([0.3, XEND + 1.0], [YR, YR], color=NEUT, lw=1.6, ls="--")
ax.text(XEND + 1.1, YR, "0 V reference\n(neutral, earth)", va="center", fontsize=9.5, color=MUTED)

ax.add_patch(Circle((0.9, YW), 0.3, facecolor="white", edgecolor=INK, lw=1.8, zorder=3))
ax.text(0.9, YW, "G", ha="center", va="center", fontsize=11, zorder=4)
ax.plot([0.9, 0.9], [YW - 0.3, YR], color=INK, lw=1.2, ls=":")

ax.plot([1.2, XB2], [YW, YW], color=INK, lw=2.4, zorder=1)
zbox(YW)
ax.text((ZX0 + ZX1) / 2, YW + 0.25, "z = R + jX of one wire", ha="center", va="bottom", fontsize=9.5, color=NOTE)

arrow(3.7, YW + 0.12, 4.4, YW + 0.12, NOTE, lw=1.8)
ax.text(4.5, YW + 0.12, "$I = I_a$", color=NOTE, va="center", fontsize=11)

for x, name in [(XB1, "bus 1"), (XB2, "bus 2")]:
    ax.plot([x, x], [YW - 0.4, YW + 0.4], color=INK, lw=4.5, solid_capstyle="butt", zorder=3)
    ax.text(x, YW + 0.52, name, ha="center", fontsize=9.5)

arrow(XB1 + 0.45, YW, XB1 + 0.45, YR, NOTE, both=True)
ax.text(XB1 + 0.55, (YW + YR) / 2, "$V_1 = V_{LN}$ = 6.35 kV\nset by the generator\n(phase a to 0 V)", ha="left", va="center", fontsize=9.5, color=NOTE)
arrow(XB2 + 0.45, YW, XB2 + 0.45, YR, NOTE, both=True)
ax.text(XB2 + 0.55, (YW + YR) / 2, "$V_2 = V_{LN}$\nfound by the solver", ha="left", va="center", fontsize=9.5, color=NOTE)

ax.annotate("", xy=(XEND - 0.2, YW - 0.6), xytext=(XB2, YW),
            arrowprops=dict(arrowstyle="-|>", color=INK, lw=2, mutation_scale=16))
ax.text(XEND - 0.05, YW - 0.6, "load: $P = P_{3\\phi}/3$\n          $Q = Q_{3\\phi}/3$", va="center", fontsize=9.5, color=NOTE)

ax.set_xlim(0.0, 12.6)
ax.set_ylim(0.2, 8.5)
ax.set_aspect("equal")
ax.axis("off")
fig.savefig(out, facecolor="white", bbox_inches="tight")
