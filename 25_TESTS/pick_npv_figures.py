"""
pick_npv_figures.py -- the two draft-position figures of "Valuing Draft Picks": the data alone, and the data with the
fitted specifications.

ASKED (Thomas, 2026-12-16): "it still seems strange to introduce a figure with star prob before introducing star prob. Is
there a way to use a similar graph to show how NPV falls with draft position while moving figure 2 to be after we have
arrived at the adopted model?"; then "split it". model_doc_figures.py's fig_picks.png had Bacon's star probability on the
left and the average NPV with three fitted curves on the right; the document now uses these two figures in its place.

READS OUTPUT_DIR/model_doc/numbers.json (model_doc_figures.py v4.x: picks.avg_curve, the average NPV over club control of
the eleven players taken at each draft position 1 to 224, in $M at the 2025-26 cap; picks.shapes[...].curve, each
specification's fitted value at those positions) and OUTPUT_DIR/model_doc/heavy.json (the 2025-26 cap). Nothing is
re-estimated: the curves are the ones Table 2 reports.

WRITES OUTPUT_DIR/pick_doc/fig_pick_npv.png (the averages alone) and OUTPUT_DIR/pick_doc/fig_pick_fits.png (the averages
with the straight line, the logarithm and the adopted star probability), in model_doc_figures.py's style.

v1.1 (2026-12-16; an editing note Thomas passed on: Figure 1's axis read "Picks 1-10" while the text says draft
positions): also draws OUTPUT_DIR/pick_doc/fig_pick_cost.png, model_doc_figures.py's first-round cost figure from the same
numbers (picks.first_round), labelled by draft position. model_doc_figures.py v4.10 carries the same label.

Run from the repo root:  python 25_TESTS/pick_npv_figures.py
"""
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from dotenv import load_dotenv

SCRIPT_VERSION = "pick_npv_figures.py v1.4 (2026-12-21)"   # v1.4: Figure 3's points "Average at each draft position" (no more than eleven players at a position: 207 of 217 have eleven); v1.3: legend "Modelled cost" and "Total clubs paid", in Thomas's words for Figure 1's paragraph; v1.2: the cost figure's legend "Market value of performance" (Thomas: "rename the term to market value")
load_dotenv(".env")
OUT = Path(os.environ["OUTPUT_DIR"])
print(SCRIPT_VERSION)

N = json.loads((OUT / "model_doc" / "numbers.json").read_text(encoding="utf-8"))
H = json.loads((OUT / "model_doc" / "heavy.json").read_text(encoding="utf-8"))
if not str(N.get("script", "")).startswith("model_doc_figures.py v4."):
    sys.exit(f"GUARD FAILED: numbers.json from {N.get('script')}")
PK = N["picks"]
avg = np.asarray(PK["avg_curve"], dtype=float)
if len(avg) != 224:
    sys.exit(f"GUARD FAILED: {len(avg)} draft positions in the average curve, not 224")
SHR = 100 / (H["cap"]["2025"] / 1e6)      # $M at the 2025-26 cap -> % of that cap
xs = np.arange(1, len(avg) + 1)

# style as model_doc_figures.py
plt.rcParams.update({"font.family": "Calibri", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
INK, MUTED, A1, A2, A3, A4 = "#2B2A28", "#8A8984", "#2F6DB5", "#D9822B", "#3E9A5B", "#9B4F96"
GRID = "#E6E5E0"
YLIM = (-3 * SHR, max(16, np.nanmax(avg[:5]) + 1) * SHR)


def base(ax):
    ax.scatter(xs, avg * SHR, s=7, color=MUTED, alpha=0.7, lw=0, zorder=2, label="Average at each draft position")
    ax.axhline(0, color=MUTED, lw=0.6)
    ax.set_xlabel("Draft position")
    ax.set_ylabel("NPV over club control (% of the salary cap)")
    ax.set_xlim(0, len(avg) + 1)
    ax.set_ylim(*YLIM)
    ax.grid(axis="y", color=GRID, lw=0.6, zorder=0)


(OUT / "pick_doc").mkdir(parents=True, exist_ok=True)
fig, ax = plt.subplots(figsize=(6.4, 2.9), dpi=200)
base(ax)
fig.tight_layout(); fig.savefig(OUT / "pick_doc" / "fig_pick_npv.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(6.4, 2.9), dpi=200)
base(ax)
for nm, col, ls, lab in (("straight line in draft position", A4, ":", "(1) Straight line"),
                         ("log of draft position", A3, "--", "(2) Logarithm of draft position"),
                         ("star probability (adopted)", A2, "-", "(4) Star value x star probability (adopted)")):
    ax.plot(xs, np.asarray(PK["shapes"][nm]["curve"], dtype=float) * SHR, color=col, lw=1.8, ls=ls, label=lab, zorder=3)
ax.legend(frameon=False, fontsize=8, loc="upper right")
fig.tight_layout(); fig.savefig(OUT / "pick_doc" / "fig_pick_fits.png"); plt.close(fig)
# Figure 1: first-round draft picks, market price and two measures of cost (as model_doc_figures.py, draft-position labels)
fr = pd.DataFrame(PK["first_round"])
fig, ax = plt.subplots(figsize=(6.4, 3.0), dpi=200)
xg = np.arange(len(fr))
wbar = 0.26
for i, (col, c_, lab) in enumerate((("value", A3, "Market value of performance"),
                                    ("cost_arb", A1, "Modelled cost"), ("cost_actual", A2, "Total clubs paid"))):
    ax.bar(xg + (i - 1) * wbar, fr[col] * SHR, width=wbar, color=c_, label=lab, zorder=3)
    for x_, v_ in zip(xg + (i - 1) * wbar, fr[col] * SHR):
        ax.text(x_, v_ + 0.4, f"{v_:.1f}", ha="center", va="bottom", fontsize=7.5, color=INK)   # 7.5: at 7, matplotlib 3.11 draws Calibri in the corner
ax.set_xticks(xg, [f"Draft positions {r.lo}-{r.hi}\n({r.n} players)" for r in fr.itertuples()], fontsize=8.5)
ax.set_ylabel("% of the salary cap, per player")
ax.grid(axis="y", color=GRID, lw=0.6, zorder=0)
ax.legend(frameon=False, fontsize=7.5, loc="upper right")
fig.tight_layout(); fig.savefig(OUT / "pick_doc" / "fig_pick_cost.png"); plt.close(fig)
print(f"wrote {OUT / 'pick_doc' / 'fig_pick_npv.png'}, fig_pick_fits.png and fig_pick_cost.png ({len(avg)} draft positions)")
