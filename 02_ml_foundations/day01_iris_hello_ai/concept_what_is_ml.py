"""
Day 1 concept visual: What is machine learning actually doing?
Traditional programming vs Machine learning -> where do the RULES come from?
Saves: visuals/00_what_is_ml.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).parent / "visuals"
OUT.mkdir(exist_ok=True)

NEUTRAL, NEUTRAL_EDGE = "#dbe4ff", "#4c6ef5"
ACCENT, ACCENT_EDGE = "#ffd8a8", "#e8590c"
TEXT = "#212529"


def box(ax, cx, cy, w, h, title, subtitle="", face=NEUTRAL, edge=NEUTRAL_EDGE):
    ax.add_patch(FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.12",
        linewidth=2, facecolor=face, edgecolor=edge))
    ax.text(cx, cy + (0.16 if subtitle else 0), title, ha="center", va="center",
            fontsize=12.5, fontweight="bold", color=TEXT)
    if subtitle:
        ax.text(cx, cy - 0.28, subtitle, ha="center", va="center", fontsize=8.5, color=TEXT)


def arrow(ax, x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                 mutation_scale=22, linewidth=2.2, color="#495057"))


def plus(ax, x, y):
    ax.text(x, y, "+", ha="center", va="center", fontsize=20, fontweight="bold", color="#495057")


fig, ax = plt.subplots(figsize=(11, 6.2))
ax.set_xlim(0, 11); ax.set_ylim(0, 10); ax.axis("off")
ax.text(5.5, 9.5, "What is machine learning actually doing?",
        ha="center", fontsize=15, fontweight="bold", color=TEXT)

# --- Traditional programming (top) ---
ax.text(0.2, 8.5, "TRADITIONAL PROGRAMMING", ha="left", fontsize=12, fontweight="bold", color=NEUTRAL_EDGE)
ax.text(0.2, 8.1, "what you do as an SDET  —  YOU write the rules", ha="left", fontsize=9.5, color=TEXT)
box(ax, 1.5, 6.7, 1.7, 1.1, "DATA", "a login attempt")
plus(ax, 2.75, 6.7)
box(ax, 4.0, 6.7, 1.7, 1.1, "RULES", "you write these", face=ACCENT, edge=ACCENT_EDGE)
arrow(ax, 5.0, 6.7, 6.9, 6.7)
box(ax, 8.1, 6.7, 1.9, 1.1, "ANSWER", "fraud / legit")

# --- Machine learning (bottom) ---
ax.text(0.2, 4.5, "MACHINE LEARNING", ha="left", fontsize=12, fontweight="bold", color=ACCENT_EDGE)
ax.text(0.2, 4.1, "you give examples + answers  —  the MACHINE writes the rules", ha="left", fontsize=9.5, color=TEXT)
box(ax, 1.5, 2.7, 1.7, 1.1, "DATA", "login attempts")
plus(ax, 2.75, 2.7)
box(ax, 4.0, 2.7, 1.7, 1.1, "ANSWERS", "fraud / legit labels")
arrow(ax, 5.0, 2.7, 6.9, 2.7)
box(ax, 8.1, 2.7, 1.9, 1.1, "MODEL", "= the RULES, learned", face=ACCENT, edge=ACCENT_EDGE)

# highlight the flip: RULES go from INPUT (top) to OUTPUT (bottom)
ax.annotate("", xy=(8.1, 3.35), xytext=(4.0, 6.15),
            arrowprops=dict(arrowstyle="-|>", color=ACCENT_EDGE, lw=1.6,
                            connectionstyle="arc3,rad=-0.28", linestyle=(0, (4, 3))))
ax.text(6.55, 4.75, "the RULES move:\ninput  →  output", ha="center", va="center",
        fontsize=10, color=ACCENT_EDGE, fontweight="bold")

fig.tight_layout()
p = OUT / "00_what_is_ml.png"
fig.savefig(p, dpi=130, bbox_inches="tight")
plt.close(fig)
print(f"saved {p}")
