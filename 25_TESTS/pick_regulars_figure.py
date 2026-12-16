"""
pick_regulars_figure.py -- the figure for "Valuing Draft Picks" showing that the star value also carries regulars.

ASKED (Thomas, 2026-12-15, a comment on the sentence "Draft positions with a higher star probability also produce more
players who become NHL regulars without becoming stars": "Would it be useful to show this? Some kind of graph with a
correlation?"; then "Yes, build it").

READS SOURCE_DIR/draft_slot_baseline.csv (Bacon's probabilities by draft position: p_star, his star probability, and
p_nhler, his probability of a 200-game NHL career). The probability of a 200-game career without becoming a star is taken
as p_nhler - p_star, which assumes every star also reaches 200 games (the document's own star count requires both); it is
never negative in his table.

WRITES OUTPUT_DIR/pick_doc/fig_pick_regulars.png (style as model_doc_figures.py) and OUTPUT_DIR/pick_doc/regulars.json
(the correlation across draft positions, the position where the non-star 200-game probability peaks, and the values the
document quotes).

v1.1 (2026-12-16; Thomas's note on Figure 3: "isn't Bacon's probability 200 games no condition on not being a star? I was
just thinking we would show the decline from 1 to the end of the draft as a line chart for both Star and 200 Games probs.
Maybe show a simple correlation?"): the figure is now both probabilities by draft position, 1 to 225, with their
correlation; the JSON keeps the earlier correlation with the non-star 200-game probability as corr_regular.

Run from the repo root:  python 25_TESTS/pick_regulars_figure.py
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

SCRIPT_VERSION = "pick_regulars_figure.py v1.1 (2026-12-16)"
load_dotenv(".env")
OUT, SRC = Path(os.environ["OUTPUT_DIR"]), Path(os.environ["SOURCE_DIR"])
print(SCRIPT_VERSION)

b = pd.read_csv(SRC / "draft_slot_baseline.csv").sort_values("draft_pick").reset_index(drop=True)
b["regular"] = b["p_nhler"] - b["p_star"]          # a 200-game career without becoming a star
if (b["regular"] < 0).any():
    sys.exit("GUARD FAILED: Bacon's 200-game probability is below his star probability at some draft position")
r_reg = float(np.corrcoef(b["p_star"], b["regular"])[0, 1])
r = float(np.corrcoef(b["p_star"], b["p_nhler"])[0, 1])   # the two probabilities, across draft positions
peak = int(b.loc[b["regular"].idxmax(), "draft_pick"])
at = {str(k): {"p_star": float(b.loc[b.draft_pick == k, "p_star"].iloc[0]),
               "p_nhler": float(b.loc[b.draft_pick == k, "p_nhler"].iloc[0]),
               "regular": float(b.loc[b.draft_pick == k, "regular"].iloc[0])} for k in (1, 10, 50, 100, 200)}

# style as model_doc_figures.py
plt.rcParams.update({"font.family": "Calibri", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
INK, MUTED, A1, A2 = "#2B2A28", "#8A8984", "#2F6DB5", "#E0782F"
GRID = "#E6E5E0"
fig, ax = plt.subplots(figsize=(6.4, 2.9), dpi=200)
ax.plot(b["draft_pick"], b["p_nhler"] * 100, color=A2, lw=1.6, zorder=3, label="Probability of a 200-game NHL career")
ax.plot(b["draft_pick"], b["p_star"] * 100, color=A1, lw=1.6, zorder=3, label="Star probability")
ax.set_xlim(1, len(b)); ax.set_ylim(0, 100)
ax.set_xlabel("Draft position")
ax.set_ylabel("Probability (%)")
ax.grid(axis="y", color=GRID, lw=0.6, zorder=0)
ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.text(0.98, 0.62, f"Correlation across the {len(b)} draft positions: {r:.2f}", transform=ax.transAxes, ha="right",
        va="top", fontsize=8, color=INK)
fig.tight_layout()
(OUT / "pick_doc").mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "pick_doc" / "fig_pick_regulars.png")
plt.close(fig)
N = {"script": SCRIPT_VERSION, "n_positions": int(len(b)), "corr": r, "corr_regular": r_reg, "peak_pick": peak, "at": at}
(OUT / "pick_doc" / "regulars.json").write_text(json.dumps(N, indent=1), encoding="utf-8")
print(f"  correlation of the two probabilities {r:.3f} over {len(b)} draft positions (with the non-star 200-game probability {r_reg:.3f})")
print(f"wrote {OUT / 'pick_doc' / 'fig_pick_regulars.png'}")
