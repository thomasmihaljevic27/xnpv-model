"""
prospect_production_pattern.py -- the raw pattern behind production in "Valuing Prospects": how often D+2 skaters reach
the NHL, and their mean remaining NPV, by production quartile, within each round group. A figure and the numbers the
text quotes.

Why (Thomas, 2026-12-17): the production subsection claimed that higher production means a better chance of reaching
the NHL and a higher remaining NPV, then went straight to the regression (Table 2) without showing the plain pattern
(the writing-style skill's N7: the raw pattern before the regression). He chose a figure by round group, so the reader
sees that production matters with draft position held roughly fixed, which is what the regression then tests.

THE ROWS are the document's: prospect_values.star_values() -> production_fits(), the skater prospect-seasons every
regression in Tables 2 to 5 is fitted on, cut to the D+2 season (k_group "1"), the season every table in the document
shows. Of those, the prospects with no production record (no season of 10 or more games in D-1, D0 or D+1, so
production is set to zero) are left out of the quartiles and counted separately: a zero there means "no record", not
"scored nothing".
  * Production is the model's measure: NHLe points per 82 games, 50/30/20 over the three seasons before D+2, rescaled
    over the seasons he has (prospect_values.add_step_two, nhle82).
  * Quartiles are cut once, on the pooled D+2 sample (pandas qcut), so every round group is split at the same
    production levels.
  * Reached the NHL: 30_OUTPUT/nhl_arrival_timing.csv (25_TESTS/nhl_arrival_timing.py), the model's own line, a first
    season of 10 or more NHL games, seen only up to the end of club control (Figure 1's definition). A D+2 prospect
    has not reached it before D+2, which the script checks.
  * Remaining NPV is remaining_M ($ millions at the 2025-26 cap) as a percent of the 2025-26 cap
    (model_doc/numbers.json heavy.cap.2025), the document's unit.
  * Round groups: round 1, round 2, rounds 3 to 7 (the arrival table's round column).
  * Intervals: 95%; the share's is Wilson's (it stays within 0 to 100% in small cells), the mean's is the normal
    approximation from the sample standard deviation over n. Each prospect appears once in D+2, so no clustering is needed.

GUARD (the run stops unless --preview): the adopted regression (draft position D+1 to D+3, production and its square,
the age discount D+1 to D+4, defenceman x production) refitted on these rows reproduces every coefficient and standard
error stored in model_doc/numbers.json (prospects.doc.coefs.adopted) to 1e-9, which shows the rows are the document's.
Also checked: every D+2 row finds its arrival record, no goaltender is in the rows, no arrival falls before D+2, and the
round groups' quartile cells add back to the pooled quartile.

OUTPUTS: OUTPUT_DIR/prospect_doc/fig_production_pattern.png and production_pattern.json (with --preview:
fig_production_pattern_preview.png and production_pattern_preview.json; prospect_doc.js uses those only for a DOC_OUT
build).
Run: python 25_TESTS/prospect_production_pattern.py   on the laptop (its 30_OUTPUT built the document's numbers.json).
     --preview on another machine with older outputs: the guard reports the largest difference instead of stopping.
"""
import json
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import statsmodels.api as sm  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
import prospect_values as PV  # noqa: E402

SCRIPT_VERSION = "prospect_production_pattern.py v1.0 (2026-12-17)"
print(SCRIPT_VERSION)
PREVIEW = "--preview" in sys.argv
OUT = Path(os.environ["OUTPUT_DIR"]) if "OUTPUT_DIR" in os.environ else PV.OUTPUT_DIR
GROUPS = ["0", "1", "2", "3", "4+"]           # D+1 .. D+5 or later
D2 = "1"                                      # k_group "1" is D+2
ROUNDS = ["Round 1", "Round 2", "Rounds 3 to 7"]
QLAB = ["Bottom", "Second", "Third", "Top"]
for name in ("arrival", "numbers"):
    p = {"arrival": OUT / "nhl_arrival_timing.csv", "numbers": OUT / "model_doc" / "numbers.json"}[name]
    print(f"  input {name}: {p.resolve()}  (modified {pd.Timestamp(p.stat().st_mtime, unit='s'):%Y-%m-%d %H:%M})")

# ---- the rows: as prospect_table_coefs.py (star_values -> production_fits), skaters still prospects -------------
sv, fitrows = PV.star_values()
fits, prow = PV.production_fits(fitrows, PV.production_rates())
prow = prow.assign(k_group=prow["k_group"].astype(str)).reset_index(drop=True)
assert set(prow["k_group"]) == set(GROUPS)
NUM = json.load(open(OUT / "model_doc" / "numbers.json", encoding="utf8"))
DOC = NUM["prospects"]["doc"]
CAP25_M = NUM["heavy"]["cap"]["2025"] / 1e6
PCT = 100 / CAP25_M                                         # $M at the 2025-26 cap -> percent of that cap

# ---- GUARD: the adopted regression on these rows gives the document's stored coefficients ------------------------
a18 = prow["past_elig"] + prow["k"]                         # age on September 15 of the valuation season, less 18
COLS = {"S": prow["p_star"], "P": prow["nhle82"], "Q": prow["nhle82"] ** 2, "A": prow["nhle82"] * a18,
        "D": prow["nhle82"] * prow["is_d"]}
assert tuple(PV.SLOT_GROUPS) == ("0", "1", "2") and tuple(PV.AGE_GROUPS) == ("0", "1", "2", "3")
BLOCKS = ([("S", g) for g in PV.SLOT_GROUPS] + [("P", g) for g in GROUPS] + [("Q", g) for g in GROUPS]
          + [("A", g) for g in PV.AGE_GROUPS] + [("D", g) for g in GROUPS])
GV = prow["k_group"].values
X = np.column_stack([np.where(GV == g, COLS[c].values, 0.0) for c, g in BLOCKS])
players = pd.factorize(prow["draftYear"].astype(str) + "-" + prow["pick"].astype(str))[0]
m = sm.OLS(prow["remaining_M"].values, X).fit(cov_type="cluster", cov_kwds={"groups": players})
worst, n_checked = 0.0, 0
for i, (c, g) in enumerate(BLOCKS):
    v = DOC["coefs"]["adopted"][g][c]
    d_ = max(abs(float(m.params[i]) - v["b"]), abs(float(m.bse[i]) - v["se"]))
    worst = max(worst, d_)
    n_checked += 1
    assert PREVIEW or d_ < 1e-9, ("adopted", g, c, float(m.params[i]), v)
print(f"  GUARD: the adopted regression's {n_checked} stored coefficients and standard errors reproduced "
      f"({'PREVIEW, largest difference %.2g' % worst if PREVIEW else 'PASS'})")

# ---- the D+2 skaters, their arrival and round ---------------------------------------------------------------
assert not prow.get("is_goalie", pd.Series(False, index=prow.index)).astype(bool).any(), "a goaltender in the rows"
arr = pd.read_csv(OUT / "nhl_arrival_timing.csv")[["draftYear", "pick", "round", "arrival_season"]]
d2 = prow[prow["k_group"] == D2].merge(arr, on=["draftYear", "pick"], how="left", validate="one_to_one")
assert d2["round"].notna().all(), "a D+2 row with no arrival record"
reached = d2["arrival_season"].notna()
assert (d2.loc[reached, "arrival_season"] >= d2.loc[reached, "draftYear"] + 1).all(), "an arrival before D+2"
d2["reached"] = reached.astype(float)
d2["rem"] = d2["remaining_M"] * PCT
d2["rg"] = np.select([d2["round"] == 1, d2["round"] == 2], ROUNDS[:2], ROUNDS[2])
assert d2["round"].between(1, 7).all()
n_all = len(d2)
rec = d2[d2["n_prod_seasons"] > 0].copy()
no_rec = d2[d2["n_prod_seasons"] == 0]
rec["q"] = pd.qcut(rec["nhle82"], 4, labels=False)
rec["dec"] = pd.qcut(rec["nhle82"], 10, labels=False)
print(f"  D+2 skater prospects: {n_all:,}; with a production record: {len(rec):,}; without: {len(no_rec):,}")


def cell(x):
    n = len(x)
    p, mu, sd = float(x["reached"].mean()), float(x["rem"].mean()), float(x["rem"].std(ddof=1)) if n > 1 else 0.0
    z = 1.96
    mid, half = (p + z * z / (2 * n)) / (1 + z * z / n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return {"n": n, "reached_pct": 100 * p, "reached_lo": 100 * float(mid - half), "reached_hi": 100 * float(mid + half),
            "rem_pct_cap": mu, "rem_lo": mu - z * sd / np.sqrt(n), "rem_hi": mu + z * sd / np.sqrt(n), "lo": float(x["nhle82"].min()), "hi": float(x["nhle82"].max())}


pooled = {QLAB[q]: cell(rec[rec["q"] == q]) for q in range(4)}
by_round = {rg: {QLAB[q]: cell(rec[(rec["q"] == q) & (rec["rg"] == rg)]) for q in range(4)} for rg in ROUNDS}
deciles = {int(k) + 1: cell(rec[rec["dec"] == k]) for k in range(10)}
# GUARD: each pooled quartile is the round cells added back together
for ql in QLAB:
    n = sum(by_round[rg][ql]["n"] for rg in ROUNDS)
    assert n == pooled[ql]["n"], ql
    for key in ("reached_pct", "rem_pct_cap"):
        back = sum(by_round[rg][ql][key] * by_round[rg][ql]["n"] for rg in ROUNDS) / n
        assert abs(back - pooled[ql][key]) < 1e-9, (ql, key)
small = [(rg, ql, by_round[rg][ql]["n"]) for rg in ROUNDS for ql in QLAB if by_round[rg][ql]["n"] < 30]
print("  quartile  production       n   reached %   remaining NPV, % of cap")
for ql in QLAB:
    c = pooled[ql]
    print(f"  {ql:8s} {c['lo']:5.2f} to {c['hi']:5.2f}  {c['n']:5d}   {c['reached_pct']:6.1f}     {c['rem_pct_cap']:7.3f}")
for rg in ROUNDS:
    print(f"  {rg:14s} n " + ", ".join(str(by_round[rg][q]["n"]) for q in QLAB)
          + "  reached " + ", ".join(f"{by_round[rg][q]['reached_pct']:.1f}" for q in QLAB)
          + "  remaining " + ", ".join(f"{by_round[rg][q]['rem_pct_cap']:.2f}" for q in QLAB))
print("  deciles, remaining NPV: " + ", ".join(f"{deciles[k]['rem_pct_cap']:.2f}" for k in range(1, 11)))
if small:
    print("  NOTE, cells under 30 prospects (wide intervals): " + "; ".join(f"{a}, {b} quartile: {c}" for a, b, c in small))

# ---- the figure: two panels, one line per round group, the pooled line in grey ------------------------------
plt.rcParams.update({"font.family": "Calibri", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
INK, MUTED, A1, A2, A3 = "#2B2A28", "#8A8984", "#2F6DB5", "#D9822B", "#3E9A5B"
LINES = [(rg, col, off) for rg, col, off in zip(ROUNDS, (A1, A2, A3), (-0.09, 0.0, 0.09))]
xs = np.arange(4)
xt = [f"{ql}\n{pooled[ql]['lo']:.1f} to {pooled[ql]['hi']:.1f}" for ql in QLAB]
fig, axes = plt.subplots(1, 2, figsize=(6.9, 3.6), dpi=200)
for ax, key, ci, title in ((axes[0], "reached_pct", "reached", "Reached the NHL (%)"),
                           (axes[1], "rem_pct_cap", "rem", "Mean remaining NPV (% of the salary cap)")):
    ax.plot(xs, [pooled[q][key] for q in QLAB], color=MUTED, lw=1.4, ls="--", zorder=2)
    for rg, col, off in LINES:
        y = [by_round[rg][q][key] for q in QLAB]
        e = [[v - by_round[rg][q][f"{ci}_lo"] for q, v in zip(QLAB, y)],
             [by_round[rg][q][f"{ci}_hi"] - v for q, v in zip(QLAB, y)]]
        ax.errorbar(xs + off, y, yerr=e, color=col, lw=1.8, marker="o", ms=3.5, elinewidth=0.9, capsize=0, zorder=3)
    ax.axhline(0, color=MUTED, lw=0.6, zorder=0)
    ax.set_xticks(xs, xt, fontsize=8)
    ax.set_xlim(-0.35, 3.35)
    ax.grid(axis="y", color="#E6E5E0", lw=0.6, zorder=0)
    ax.set_title(title, fontsize=9.5, color=INK, loc="left")
axes[0].set_ylim(0, 100)
handles = [plt.Line2D([], [], color=col, lw=1.8, marker="o", ms=3.5) for _, col, _ in LINES]
handles.append(plt.Line2D([], [], color=MUTED, lw=1.4, ls="--"))
labels = [f"{rg} ({sum(by_round[rg][q]['n'] for q in QLAB):,} prospects)" for rg in ROUNDS]
labels.append(f"All rounds ({len(rec):,} prospects)")
fig.subplots_adjust(left=0.07, right=0.99, top=0.92, bottom=0.30, wspace=0.22)
fig.text(0.53, 0.135, "Production quartile in D+2 (NHLe points per 82 games)", ha="center", fontsize=9, color=INK)
fig.legend(handles, labels, frameon=False, fontsize=8, loc="lower center", ncol=2, bbox_to_anchor=(0.53, -0.01))
(OUT / "prospect_doc").mkdir(exist_ok=True)
sfx = "_preview" if PREVIEW else ""
png = OUT / "prospect_doc" / f"fig_production_pattern{sfx}.png"
fig.savefig(png, bbox_inches="tight")
plt.close(fig)

js = OUT / "prospect_doc" / f"production_pattern{sfx}.json"
json.dump({"script": SCRIPT_VERSION, "guard": "preview" if PREVIEW else "strict", "season": "D+2",
           "n_d2": n_all, "n_record": len(rec), "n_no_record": len(no_rec),
           "no_record": cell(no_rec) if len(no_rec) else None,
           "quartiles": pooled, "by_round": by_round, "deciles": deciles,
           "small_cells": [{"round": a, "quartile": b, "n": c} for a, b, c in small]},
          open(js, "w", encoding="utf8"), indent=1)
print(f"  wrote {png}\n  wrote {js}")
