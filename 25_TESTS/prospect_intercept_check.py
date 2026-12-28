"""
prospect_intercept_check.py v1.1 (2026-12-28) -- what an intercept would do to the prospect regressions.

Karl's comment on Table 5 of "Valuing Prospects" (2026-12-26): "Running regressions without intercepts can lead to issues. It
is better to include an intercept, and just have a base draft season to which the others are compared."
Measured in October for the draft-position regression only (session 2026-10-16b); this measures the adopted regression too.
Changes no model output. Reads OUTPUT_DIR; run it on the lockout-corrected outputs:
    $env:OUTPUT_DIR = "<repo>/30_OUTPUT/_lockout_corrected"

His form: an intercept, a dummy for each season group but the first, and every term beside its difference from the first
group. An intercept for each season group is the same regression written another way (checked below: same fitted values), so
the group form is used for reading. "None" is the adopted model.
v1.1: also writes prospect_doc/intercept_check.json in OUTPUT_DIR, the figures prospect_doc.js quotes.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "20_CODE"))
import prospect_values as PV                                                      # the model's own rows and terms

CAP_M = 95.5                                                                      # the 2025-26 cap, $M
LAB = {"0": "D+1", "1": "D+2", "2": "D+3", "3": "D+4", "4+": "D+5 on"}
G = list(LAB)


def design(d, cols_by, intercept):
    """Block design: each group's terms times its dummy. intercept: 'none', 'one' (one constant), 'group' (one a season)."""
    gv, X, names = d["k_group"].astype(str).values, [], []
    if intercept == "one":
        X.append(np.ones(len(d))); names.append(("all", "const"))
    for g in G:
        on = (gv == g).astype(float)
        if intercept == "group":
            X.append(on); names.append((g, "const"))
        for c in cols_by[g]:
            X.append(np.where(on == 1, d[c].values, 0.0)); names.append((g, c))
    return np.column_stack(X), names


def ols(d, X):
    who = pd.factorize(d["draftYear"].astype(str) + "-" + d["pick"].astype(str))[0]
    return sm.OLS(d["y"].values, X).fit(cov_type="cluster", cov_kwds={"groups": who})


def joint(m, names, pick):
    idx = [i for i, n in enumerate(names) if pick(n)]
    R = np.zeros((len(idx), len(names))); R[range(len(idx)), idx] = 1
    return float(m.wald_test(R, scalar=True, use_f=False).pvalue)


def karl_form(d, cols_by):
    """An intercept, dummies for groups 2-5, the terms, and the terms times those dummies (base season D+1). Terms absent
    from the base group's model or from a later group are entered so the column space matches the group form."""
    gv = d["k_group"].astype(str).values
    X = [np.ones(len(d))] + [(gv == g).astype(float) for g in G[1:]]
    for c in cols_by["0"]:
        here = [g for g in G if c in cols_by[g]]
        X.append(np.where(np.isin(gv, here), d[c].values, 0.0))                   # the base season's coefficient
        X += [np.where(gv == g, d[c].values, 0.0) for g in here[1:]]              # each later season's difference
    return np.column_stack(X)


def report(title, d, cols_by, traded, value_cols):
    print(f"\n==== {title}: {len(d):,} prospect-seasons")
    base, keep = None, {"rows": int(len(d))}
    for form in ("none", "one", "group"):
        X, names = design(d, cols_by, form)
        m = ols(d, X)
        rss = float(((d["y"] - m.fittedvalues) ** 2).sum())
        print(f"\n -- intercept: {form}; R-squared from zero {1 - rss / float((d['y'] ** 2).sum()):.4f}")
        for g in G:
            print(f"  {LAB[g]:<7}" + "; ".join(f"{c} {m.params[i]:.4f} ({m.bse[i]:.4f}) p={m.pvalues[i]:.4f}"
                                             for i, (gg, c) in enumerate(names) if gg == g))
        if form == "one":
            print(f"  constant {m.params[0]:.4f} ({m.bse[0]:.4f}) p={m.pvalues[0]:.4f}")
        if form == "group":
            keep["p_joint"] = joint(m, names, lambda n: n[1] == "const")
            keep["p_by_season"] = {g: float(m.pvalues[names.index((g, "const"))]) for g in G}
            print(f"  the five intercepts together: p = {joint(m, names, lambda n: n[1] == 'const'):.4f}")
            print(f"  largest gap in fitted value from Karl's form (base season D+1): "
                  f"{np.abs(ols(d, karl_form(d, cols_by)).fittedvalues - m.fittedvalues).max():.1e}")
        b = dict(zip(names, m.params))
        v = traded.apply(lambda r: b.get(("all", "const"), 0) + b.get((r["k_group"], "const"), 0)
                         + sum(b[(r["k_group"], c)] * r[c] for c in cols_by[r["k_group"]]), axis=1)
        if form == "none":
            base = v
            keep["r2_none"] = 1 - rss / float((d["y"] ** 2).sum())
            gap = float((v - traded[value_cols]).abs().max())
            print(f"  GUARD: the traded prospects' values equal the model's, largest gap {gap:.1e}")
            assert gap < 1e-6, gap
        if form == "group":
            keep["traded"], keep["mean_abs_change_pct_cap"] = int(len(v)), float(np.abs(v - base).mean())
        out = [("all", v.index == v.index)] + [(n, traded["drafted"] == t) for n, t in (("drafted", True), ("undrafted", False))]
        for n, on in out:
            if on.any():
                print(f"  traded {n} ({int(on.sum())}): total {v[on].sum():.2f}% of the cap (adopted {base[on].sum():.2f}); below zero "
                      f"{int((v[on] < 0).sum())}; average absolute change {np.abs(v[on] - base[on]).mean():.3f}, largest "
                      f"{np.abs(v[on] - base[on]).max():.3f}")
        suz = traded["player_name"].eq("Nick Suzuki")
        print(f"  Nick Suzuki: {v[suz].iloc[0]:.2f}%")
    return keep


def main():
    print(__doc__.strip().splitlines()[0]); print("OUTPUT_DIR", PV.OUTPUT_DIR)
    _, rows = PV.star_values()
    _, d = PV.production_fits(rows, PV.production_rates())
    pr = rows[rows["prospect"]].copy()
    for f in (pr, d):
        f["y"] = f["remaining_M"] / CAP_M * 100
    t = pd.read_csv(PV.OUTPUT_DIR / "prospect_values.csv", low_memory=False)
    t["drafted"] = t["draftYear"].notna() & t["pick"].notna()
    slot = t[t["value_slot_only_M"].notna() & t["drafted"] & t["star_value_M"].notna()].copy()
    slot["v"] = slot["value_slot_only_M"] / CAP_M * 100
    slot_out = report("Draft position alone (Table 1)", pr, {g: ["p_star"] for g in G}, slot, "v")
    t = t[t["nhle82"].notna() & t["value_M"].notna()].copy()
    t["p_star"] = t["p_star"].fillna(0.0)
    t["nhle82_sq"], t["prod_x_age"] = t["nhle82"] ** 2, t["nhle82"] * t["past_elig"]
    t["d_x_prod"] = t["nhle82"] * t["is_d_model"].astype(float)
    t["v"] = t["value_M"] / CAP_M * 100
    adopted_out = report("The adopted model (Table 5), skaters", d, {g: PV.cols_for(g, "main") for g in G}, t, "v")
    out = PV.OUTPUT_DIR / "prospect_doc" / "intercept_check.json"
    out.write_text(json.dumps({"script": "prospect_intercept_check.py v1.1", "slot": slot_out, "adopted": adopted_out}, indent=1), encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
