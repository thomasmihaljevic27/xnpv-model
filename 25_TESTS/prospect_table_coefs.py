"""
prospect_table_coefs.py -- each season's coefficients for every regression in Tables 2 to 4 of "Valuing Prospects".

Why (Thomas, 2026-12-16): Tables 2 to 4 listed each candidate regression with one pooled R-squared and its test, so the
interaction terms' coefficients by season were not shown; he asked that each table take Table 5's style (terms down,
D+1 to D+5 across), one block per regression ("Panels like Table 5"). prospect_doc_figures.py stored the coefficients
of only eight of the twelve regressions; this script fits all twelve on the same rows with the same engine and writes
them to 30_OUTPUT/prospect_doc/table_coefs.json, which prospect_doc.js reads.

The engine is prospect_doc_figures.py's, copied: the rows are prospect_values.production_fits' skater prospect-seasons;
each term enters as the term times the dummy for its season group, through zero; standard errors clustered by player
(draftYear-pick); two-sided p-values from the normal. Columns: S star probability, P production (NHLe points per 82),
Q production squared, A production x (age on September 15 less 18), F age less 18 (the flat form), D defenceman x
production, DQ defenceman x production squared.

GUARDS (the run stops on either): every coefficient and standard error of the eight regressions stored in
30_OUTPUT/model_doc/numbers.json (prospects.doc.coefs) is reproduced to 1e-9 (percent of nothing: $M at the 2025-26
cap, as stored), and every regression's pooled R-squared equals prospects.doc.models[name].r2 to 1e-9. Together they
show the rows and the engine are the document's.

Run: python 25_TESTS/prospect_table_coefs.py   (OUTPUT_DIR and SOURCE_DIR from .env, as every script) on the machine whose
30_OUTPUT built the document's numbers.json (the laptop). --preview (another machine, older outputs) loosens the guards
to report the largest difference and writes table_coefs_preview.json, which prospect_doc.js uses only for a DOC_OUT build.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
import prospect_values as PV  # noqa: E402

SCRIPT_VERSION = "prospect_table_coefs.py v1.0 (2026-12-16)"
print(SCRIPT_VERSION)
PREVIEW = "--preview" in sys.argv
OUT = Path(os.environ["OUTPUT_DIR"]) if "OUTPUT_DIR" in os.environ else PV.OUTPUT_DIR
GROUPS = ["0", "1", "2", "3", "4+"]
EARLY = ("0", "1", "2")                     # draft position in D+1 to D+3 (prospect_values.SLOT_GROUPS)
AGEG = ("0", "1", "2", "3")                 # the age discount in D+1 to D+4 (prospect_values.AGE_GROUPS)
assert tuple(PV.SLOT_GROUPS) == EARLY and tuple(PV.AGE_GROUPS) == AGEG

# ---- the rows: as prospect_doc_figures.py (star_values -> production_fits), skaters still prospects -------------
sv, fitrows = PV.star_values()
fits, prow = PV.production_fits(fitrows, PV.production_rates())
prow = prow.assign(k_group=prow["k_group"].astype(str)).reset_index(drop=True)
assert set(prow["k_group"]) == set(GROUPS)
a18 = prow["past_elig"] + prow["k"]                        # his age on September 15 of the valuation season, less 18
prow["S"], prow["P"], prow["Q"] = prow["p_star"], prow["nhle82"], prow["nhle82"] ** 2
prow["A"], prow["F"] = prow["nhle82"] * a18, a18
prow["D"], prow["DQ"] = prow["nhle82"] * prow["is_d"], prow["nhle82"] ** 2 * prow["is_d"]

Y = prow["remaining_M"].values
PLAYERS = pd.factorize(prow["draftYear"].astype(str) + "-" + prow["pick"].astype(str))[0]
GV = prow["k_group"].values


def by(col, groups=GROUPS):
    return [(col, g) for g in groups]


S_E, P_ALL, Q_ALL = by("S", EARLY), by("P"), by("Q")
MODELS = {   # the twelve regressions of Tables 2-4, as prospect_doc_figures.MODELS names them
    "slot": by("S"), "lin_alone": by("P"), "slot_lin": by("S") + by("P"), "slot_linsq": by("S") + by("P") + by("Q"),
    "s2": S_E + P_ALL + Q_ALL, "s2_sq_alone": S_E + Q_ALL,
    "s3_flat": S_E + P_ALL + Q_ALL + by("F", AGEG), "s3": S_E + P_ALL + Q_ALL + by("A", AGEG),
    "s3_both": S_E + P_ALL + Q_ALL + by("F", AGEG) + by("A", AGEG), "s3_age_late": S_E + P_ALL + Q_ALL + by("A"),
    "adopted": S_E + P_ALL + Q_ALL + by("A", AGEG) + by("D"),
    "adopted_dq": S_E + P_ALL + Q_ALL + by("A", AGEG) + by("D") + by("DQ"),
}

OUTJ, R2 = {}, {}
for nm, blocks in MODELS.items():
    X = np.column_stack([np.where(GV == g, prow[c].values, 0.0) for c, g in blocks])
    m = sm.OLS(Y, X).fit(cov_type="cluster", cov_kwds={"groups": PLAYERS})
    tab = {g: {} for g in GROUPS}
    for i, (c, g) in enumerate(blocks):
        b, se = float(m.params[i]), float(m.bse[i])
        tab[g][c] = {"b": b, "se": se, "p": float(2 * stats.norm.sf(abs(b / se)))}
    fv = m.fittedvalues
    OUTJ[nm] = {"coefs": tab, "r2": float(m.rsquared),
                "season_r2": {g: 1 - float(np.sum((Y[GV == g] - fv[GV == g]) ** 2)) / float(np.sum(Y[GV == g] ** 2))
                              for g in GROUPS},
                "rows": {g: int((GV == g).sum()) for g in GROUPS}}

# ---- GUARDS: the document's stored coefficients and R-squareds ------------------------------------------------
DOC = json.load(open(OUT / "model_doc" / "numbers.json", encoding="utf8"))["prospects"]["doc"]
n_checked, worst = 0, 0.0
for nm, tab in DOC["coefs"].items():
    if nm not in OUTJ:
        continue
    for g, terms in tab.items():
        for c, v in terms.items():
            mine = OUTJ[nm]["coefs"][g][c]
            d_ = max(abs(mine["b"] - v["b"]), abs(mine["se"] - v["se"]))
            worst = max(worst, d_)
            assert PREVIEW or d_ < 1e-9, (nm, g, c, mine, v)
            n_checked += 1
for nm in OUTJ:
    worst = max(worst, abs(OUTJ[nm]["r2"] - DOC["models"][nm]["r2"]))
    assert PREVIEW or abs(OUTJ[nm]["r2"] - DOC["models"][nm]["r2"]) < 1e-9, (nm, OUTJ[nm]["r2"], DOC["models"][nm]["r2"])
print(f"  GUARD: {n_checked} stored coefficients and standard errors reproduced; all {len(OUTJ)} pooled R-squareds "
      f"equal the document's ({'PREVIEW, largest difference %.2g' % worst if PREVIEW else 'PASS'})")

(OUT / "prospect_doc").mkdir(exist_ok=True)
NAME = "table_coefs_preview.json" if PREVIEW else "table_coefs.json"
json.dump({"script": SCRIPT_VERSION, "guard": "preview" if PREVIEW else "strict", "rows": len(prow), "models": OUTJ},
          open(OUT / "prospect_doc" / NAME, "w", encoding="utf8"), indent=1)
print(f"  wrote {OUT / 'prospect_doc' / NAME} ({len(OUTJ)} regressions, {len(prow):,} prospect-seasons)")
